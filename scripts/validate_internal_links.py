#!/usr/bin/env python3
"""Fail-closed local-link validator for the Jekyll docs site."""
from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path
import html
import re
import sys
from urllib.parse import unquote, urlsplit

ROOT = Path(__file__).resolve().parents[1]
DOCS = ROOT / "docs"
MD_LINK = re.compile(r"!?\[[^\]]*\]\(\s*(<[^>]+>|[^)\s]+)")
LIQUID = re.compile(r"\{\{\s*(['\"])(.*?)\1\s*\|\s*relative_url\s*\}\}")
FENCE = re.compile(r"(?ms)^[ \t]*(\x60{3,}|~{3,}).*?^[ \t]*\1[ \t]*$")
INLINE = re.compile(r"(?<!\x60)\x60+[^\x60\n]*\x60+(?!\x60)")


class Links(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.values: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self._collect(attrs)

    def handle_startendtag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self._collect(attrs)

    def _collect(self, attrs: list[tuple[str, str | None]]) -> None:
        for name, value in attrs:
            if name.lower() in {"href", "src", "poster"} and value:
                self.values.append(value.strip())


def extract_links(text: str) -> list[str]:
    """Collect Markdown, HTML and statically-resolvable Liquid links."""
    text = INLINE.sub("", FENCE.sub("", text))
    values = [match.group(2) for match in LIQUID.finditer(text)]
    markdown_links = [match.group(1).strip("<>") for match in MD_LINK.finditer(text)]
    values.extend(link for link in markdown_links if not link.startswith(("{{", "{%")))
    parser = Links()
    try:
        parser.feed(text)
        parser.close()
    except Exception:
        # Markdown is not required to be valid HTML.
        pass
    values.extend(value for value in parser.values if "{{" not in value and "{%" not in value)
    return list(dict.fromkeys(values))


def resolve(source: Path, raw: str, docs: Path) -> Path | None:
    """Resolve a local URL to a source file; return None for non-local URLs."""
    value = html.unescape(raw.strip())
    if not value or value.startswith("#") or "{{" in value or "{%" in value:
        return None
    parts = urlsplit(value)
    if parts.scheme or parts.netloc:
        return None
    route = unquote(parts.path)
    if not route:
        return None
    target = docs / route.lstrip("/") if route.startswith("/") else source.parent / route
    target = target.resolve()
    try:
        target.relative_to(docs.resolve())
    except ValueError:
        return target
    candidates = [target]
    if route.endswith("/"):
        candidates.extend([target / "index.md", target / "index.html"])
    elif target.suffix.lower() == ".html":
        candidates.insert(0, target.with_suffix(".md"))
    elif not target.suffix:
        candidates.extend([target.with_suffix(".md"), target / "index.md", target / "index.html"])
    return next((candidate for candidate in candidates if candidate.is_file()), candidates[0])


def validate_docs(docs: Path = DOCS) -> tuple[list[str], int, int]:
    """Return (errors, scanned page count, local link count)."""
    pages = sorted(
        path for path in docs.rglob("*")
        if path.is_file()
        and path.suffix.lower() in {".md", ".html", ".htm"}
        and not any(part in {"_site", ".jekyll-cache"} for part in path.parts)
    )
    errors: list[str] = []
    checked = 0
    for page in pages:
        try:
            content = page.read_text(encoding="utf-8")
        except (OSError, UnicodeDecodeError) as exc:
            errors.append("%s: cannot read: %s" % (page, exc))
            continue
        for raw in extract_links(content):
            target = resolve(page, raw, docs)
            if target is not None:
                checked += 1
                if not target.is_file():
                    errors.append("%s: broken local link %r" % (page.relative_to(docs), raw))
    return errors, len(pages), checked


def main() -> int:
    if not DOCS.is_dir():
        print("FAIL: docs/ is missing", file=sys.stderr)
        return 1
    errors, pages, links = validate_docs()
    print("Scanned %d pages; checked %d local links." % (pages, links))
    for error in errors:
        print("FAIL: " + error, file=sys.stderr)
    if errors:
        print("FAIL: %d broken local link(s)." % len(errors), file=sys.stderr)
        return 1
    print("PASS: all discovered local documentation links resolve.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
