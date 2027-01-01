"""Generate honest IQRA log structure without overwriting curated study notes.

The generator creates blank structure for Surahs 011–040 when absent. If the
complete range already exists, it validates catalogue alignment and preserves
the existing learning/application text verbatim.
"""
from __future__ import annotations

import argparse
import json
import re
from pathlib import Path
from typing import Any

ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT / "data" / "surahs.json"
LOG_PATH = ROOT / "docs" / "iqra" / "IQRA-LOG.md"
FIRST_SURAH = 11
LAST_SURAH = 40
NOT_FILLED = "NOT FILLED"


def load_catalogue(path: Path = DATA_PATH) -> list[dict[str, Any]]:
    """Load and strictly validate the complete 114-Surah metadata catalogue."""
    payload = json.loads(path.read_text(encoding="utf-8"))
    surahs = payload.get("surahs")
    if payload.get("total_surahs") != 114 or not isinstance(surahs, list) or len(surahs) != 114:
        raise ValueError("Catalogue must declare exactly 114 Surahs")
    numbers: list[int] = []
    for item in surahs:
        if not isinstance(item, dict):
            raise ValueError("Every Surah record must be an object")
        number = item.get("number")
        name = item.get("name")
        ayah_count = item.get("ayah_count")
        if type(number) is not int or type(ayah_count) is not int:
            raise ValueError("Surah number and ayah_count must be integers")
        if not isinstance(name, str) or not name.strip():
            raise ValueError(f"Surah {number}: name must be non-empty text")
        if ayah_count <= 0:
            raise ValueError(f"Surah {number}: ayah_count must be positive")
        numbers.append(number)
    if numbers != list(range(1, 115)):
        raise ValueError("Surah numbers must be unique and contiguous from 1 to 114")
    return surahs


def render_entries(surahs: list[dict[str, Any]]) -> str:
    """Render the requested 011–040 entries as blank placeholders."""
    selected = [item for item in surahs if FIRST_SURAH <= item["number"] <= LAST_SURAH]
    if [item["number"] for item in selected] != list(range(FIRST_SURAH, LAST_SURAH + 1)):
        raise ValueError("Catalogue does not contain every Surah from 011 through 040")
    blocks = []
    for item in selected:
        blocks.append(
            f"## Surah {item['number']:03d} — {item['name']}\n\n"
            f"- **আয়াত:** {item['ayah_count']}\n"
            f"- **শিক্ষা (এক লাইন):** {NOT_FILLED}\n"
            f"- **কাজে লাগানো (এক লাইন):** {NOT_FILLED}\n"
            f"- **আমার নিজের ভাষায়:** \n"
        )
    return "\n---\n\n".join(blocks)


def _validate_existing_entries(log_text: str, surahs: list[dict[str, Any]]) -> None:
    """Validate all target headings/metadata/fields without changing their text."""
    selected = [item for item in surahs if FIRST_SURAH <= item["number"] <= LAST_SURAH]
    blocks = re.split(r"(?=^## Surah \d{3} — )", log_text, flags=re.MULTILINE)
    target_blocks = [
        block for block in blocks
        if re.match(r"^## Surah (\d{3}) — ", block)
        and FIRST_SURAH <= int(re.match(r"^## Surah (\d{3}) — ", block).group(1)) <= LAST_SURAH
    ]
    if len(target_blocks) != LAST_SURAH - FIRST_SURAH + 1:
        raise ValueError("Target range must contain exactly 30 complete Surah entries")
    for item, block in zip(selected, target_blocks):
        heading = f"## Surah {item['number']:03d} — {item['name']}"
        if not block.startswith(heading + "\n"):
            raise ValueError(f"Surah {item['number']:03d}: heading/name mismatch")
        if not re.search(rf"^- \*\*আয়াত:\*\* {item['ayah_count']}\s*$", block, re.MULTILINE):
            raise ValueError(f"Surah {item['number']:03d}: ayah count mismatch")
        education = re.search(r"^- \*\*শিক্ষা \(এক লাইন\):\*\*\s*(.*?)\s*$", block, re.MULTILINE)
        application = re.search(r"^- \*\*কাজে লাগানো \(এক লাইন\):\*\*\s*(.*?)\s*$", block, re.MULTILINE)
        personal = re.search(r"^- \*\*আমার নিজের ভাষায়:\*\*[ \t]*(.*?)[ \t]*$", block, re.MULTILINE)
        if not education or not education.group(1).strip():
            raise ValueError(f"Surah {item['number']:03d}: education field missing")
        if not application or not application.group(1).strip():
            raise ValueError(f"Surah {item['number']:03d}: application field missing")
        if not personal or personal.group(1).strip():
            raise ValueError(f"Surah {item['number']:03d}: personal-language field must remain blank")


def append_entries(log_text: str, surahs: list[dict[str, Any]]) -> str:
    """Append once; validate and preserve a complete pre-existing curated range."""
    target_numbers = set(range(FIRST_SURAH, LAST_SURAH + 1))
    heading_numbers = [
        int(match.group(1))
        for match in re.finditer(r"^## Surah (\d{3}) — ", log_text, flags=re.MULTILINE)
    ]
    if len(heading_numbers) != len(set(heading_numbers)):
        raise ValueError("Duplicate Surah headings found; refusing to overwrite")
    present = set(heading_numbers) & target_numbers
    if present:
        if present != target_numbers:
            raise ValueError("Some target entries already exist or are missing; refusing partial range")
        _validate_existing_entries(log_text, surahs)
        return log_text
    last_heading = re.findall(r"^## Surah (\d{3}) — ", log_text, flags=re.MULTILINE)
    if not last_heading or int(last_heading[-1]) != 10:
        raise ValueError("Expected the existing IQRA log to end its Surah sequence at 010")
    return log_text.rstrip() + "\n\n---\n\n" + render_entries(surahs) + "\n"


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="check generated structure without writing")
    args = parser.parse_args()
    current = LOG_PATH.read_text(encoding="utf-8")
    updated = append_entries(current, load_catalogue())
    if args.check:
        if updated != current:
            raise SystemExit("IQRA-LOG is missing Surah 011–040 entries")
        print("PASS: Surah 011–040 structure matches data/surahs.json; curated notes preserved")
        return 0
    if updated != current:
        LOG_PATH.write_text(updated, encoding="utf-8")
        print("Generated 30 blank IQRA entries (Surah 011–040).")
    else:
        print("No change: validated existing Surah 011–040 entries; curated notes preserved.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
