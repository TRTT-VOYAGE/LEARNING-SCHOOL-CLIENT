#!/usr/bin/env python3
"""Append merged pull-request evidence to the Owner's Kun-Mizan Gist ledger.

The workflow supplies a gist-scoped classic PAT as GIST_TOKEN and a
read-only Actions GITHUB_TOKEN for retrieving the merged PR's commit count.
"""

from __future__ import annotations

import json
import os
import re
import sys
from pathlib import Path
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen

API_ROOT = "https://api.github.com"
GIST_FILENAME = "kun-mizaan-loop.md"
API_VERSION = "2022-11-28"


class LedgerError(RuntimeError):
    """Raised when the ledger cannot be updated safely."""


def api_request(url: str, token: str, method: str = "GET", payload: dict | None = None) -> dict:
    headers = {
        "Accept": "application/vnd.github+json",
        "Authorization": f"Bearer {token}",
        "X-GitHub-Api-Version": API_VERSION,
        "User-Agent": "TRTT-Kun-Mizan-Gist-Ledger",
    }
    data = None
    if payload is not None:
        headers["Content-Type"] = "application/json"
        data = json.dumps(payload, ensure_ascii=False).encode("utf-8")
    request = Request(url, data=data, headers=headers, method=method)
    try:
        with urlopen(request, timeout=20) as response:
            return json.loads(response.read().decode("utf-8"))
    except HTTPError as exc:
        raise LedgerError(f"GitHub API request failed with HTTP {exc.code}.") from None
    except URLError:
        raise LedgerError("GitHub API request failed; check network access and retry.") from None
    except (UnicodeDecodeError, json.JSONDecodeError):
        raise LedgerError("GitHub API returned an unreadable JSON response.") from None


def clean_cell(value: object) -> str:
    """Keep Markdown table cells on one line and prevent column injection."""
    text = str(value).replace("|", "&#124;")
    return re.sub(r"\s+", " ", text).strip()


def split_cells(line: str) -> list[str]:
    return [cell.strip() for cell in line.strip().strip("|").split("|")]


def render_row(cells: list[str]) -> str:
    return "| " + " | ".join(cells) + " |"


def update_ledger_table(content: str, pr_number: int, title: str, commits: int, merged_date: str) -> str:
    """Add or refresh one merged-PR row; remove stale in-progress rows."""
    lines = content.splitlines()
    table_start = None
    for index in range(len(lines) - 1):
        if lines[index].lstrip().startswith("|") and lines[index + 1].lstrip().startswith("|"):
            header = split_cells(lines[index])
            if len(header) >= 3 and header[0].lower() == "pr" and header[1].lower() == "work":
                table_start = index
                break
    if table_start is None:
        raise LedgerError(f"Could not find the PR table in {GIST_FILENAME}.")

    table_end = table_start
    while table_end < len(lines) and lines[table_end].lstrip().startswith("|"):
        table_end += 1

    old_header = split_cells(lines[table_start])
    if len(old_header) == 4 and [x.lower() for x in old_header] == ["pr", "work", "commits", "status"]:
        header = ["PR", "Work", "Commits", "Date (UTC)", "Status"]
    elif len(old_header) == 5 and [x.lower() for x in old_header] in (
        ["pr", "work", "commits", "date (utc)", "status"],
        ["pr", "work", "commits", "date", "status"],
    ):
        header = ["PR", "Work", "Commits", "Date (UTC)", "Status"]
    else:
        raise LedgerError("The PR table columns differ from the expected ledger format.")

    separator = render_row(["---"] * len(header))
    rows: list[list[str]] = []
    target_pr = f"#{pr_number}"
    new_row = [target_pr, clean_cell(title), str(commits), merged_date, "Merged"]
    found_target = False

    for raw_line in lines[table_start + 2:table_end]:
        cells = split_cells(raw_line)
        if len(cells) == 4:
            pr, work, count, status = cells
            date = "—"
            cells = [pr, work, count, date, status]
        elif len(cells) == 5:
            cells = cells[:]
        else:
            raise LedgerError("A PR table row has an unexpected number of columns.")

        # The current Gist has a single 'Next ... In progress' placeholder.
        # Remove stale in-progress rows as requested by the Owner.
        if cells[0].strip().lower() == "next" or cells[4].strip().lower() == "in progress":
            continue

        if cells[0].strip() == target_pr:
            if found_target:
                continue
            rows.append(new_row)
            found_target = True
        else:
            rows.append(cells)

    if not found_target:
        rows.append(new_row)

    rebuilt = [render_row(header), separator] + [render_row(row) for row in rows]
    return "\n".join(lines[:table_start] + rebuilt + lines[table_end:]) + ("\n" if content.endswith("\n") else "")


def main() -> int:
    event_path = os.environ.get("GITHUB_EVENT_PATH")
    gist_token = os.environ.get("GIST_TOKEN")
    github_token = os.environ.get("GITHUB_TOKEN")
    gist_id = os.environ.get("GIST_ID", "")
    expected_repo = os.environ.get("EXPECTED_REPOSITORY", "TRTT-VOYAGE/TRTT-DIAMOND-AI-PLATFORM")

    if not event_path or not Path(event_path).is_file():
        raise LedgerError("GitHub event payload is unavailable.")
    event = json.loads(Path(event_path).read_text(encoding="utf-8"))
    pr_event = event.get("pull_request") or {}

    if event.get("action") != "closed" or pr_event.get("merged") is not True:
        print("Not a merged pull_request.closed event; no Gist change made.")
        return 0
    if (event.get("repository") or {}).get("full_name") != expected_repo:
        raise LedgerError("Event repository does not match the configured repository.")
    if (pr_event.get("base") or {}).get("ref") != "main":
        print("Merged PR did not target main; no Gist change made.")
        return 0

    # Fork-origin PR workflows do not receive repository secrets under pull_request.
    # Skip safely instead of failing or trying an alternate privilege path.
    if not gist_token:
        print("::notice::GIST_TOKEN is unavailable; Gist update skipped (for example, fork PR secrets are withheld).")
        return 0
    if not github_token:
        raise LedgerError("GITHUB_TOKEN is unavailable; cannot read the merged PR commit count.")
    if gist_id != "f837753ba2183b805ca469c761abdd68":
        raise LedgerError("GIST_ID does not match the Owner-approved Kun-Mizan Gist.")

    pr_number = pr_event.get("number")
    if not isinstance(pr_number, int):
        raise LedgerError("Merged PR number is missing or invalid.")

    repo_api = f"{API_ROOT}/repos/{expected_repo}"
    pr_data = api_request(f"{repo_api}/pulls/{pr_number}", github_token)
    if pr_data.get("merged") is not True or (pr_data.get("base") or {}).get("ref") != "main":
        raise LedgerError("GitHub PR API does not confirm a merged PR targeting main.")

    merged_at = pr_data.get("merged_at")
    if not isinstance(merged_at, str) or len(merged_at) < 10:
        raise LedgerError("GitHub did not provide a valid merged_at timestamp.")
    merged_date = merged_at[:10]  # GitHub timestamp is UTC.
    commits = pr_data.get("commits")
    if not isinstance(commits, int) or commits < 1:
        raise LedgerError("GitHub did not provide a valid commit count.")

    gist_url = f"{API_ROOT}/gists/{gist_id}"
    gist = api_request(gist_url, gist_token)
    files = gist.get("files") or {}
    target_file = files.get(GIST_FILENAME)
    if not isinstance(target_file, dict) or not isinstance(target_file.get("content"), str):
        raise LedgerError(f"The Gist does not contain readable {GIST_FILENAME} content.")
    if target_file.get("truncated") is True:
        raise LedgerError("GitHub marked the Gist file as truncated; refusing a partial rewrite.")

    old_content = target_file["content"]
    new_content = update_ledger_table(
        old_content,
        pr_number,
        clean_cell(pr_data.get("title", pr_event.get("title", "Untitled PR"))),
        commits,
        merged_date,
    )
    if new_content == old_content:
        print(f"PR #{pr_number} is already reconciled; no Gist update needed.")
        return 0

    api_request(
        gist_url,
        gist_token,
        method="PATCH",
        payload={"files": {GIST_FILENAME: {"content": new_content}}},
    )
    print(f"Updated {GIST_FILENAME} with merged PR #{pr_number} ({commits} commits, {merged_date} UTC).")
    return 0


if __name__ == "__main__":
    try:
        raise SystemExit(main())
    except LedgerError as exc:
        print(f"::error::{exc}", file=sys.stderr)
        raise SystemExit(1)
