#!/usr/bin/env python3
"""Validate and assemble the dependency-free Learning School demo site."""
from __future__ import annotations

from html.parser import HTMLParser
from pathlib import Path
import shutil
import sys

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "index.html"
ASSETS = ROOT / "assets"
OUTPUT = ROOT / "dist"


class SiteValidator(HTMLParser):
    def __init__(self) -> None:
        super().__init__(convert_charrefs=True)
        self.lang = ""
        self.title = 0
        self.h1 = 0
        self.main = 0
        self.viewport = False
        self.ids: set[str] = set()
        self.references: list[str] = []
        self.errors: list[str] = []

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        values = dict(attrs)
        if tag == "html":
            self.lang = values.get("lang") or ""
        elif tag == "title":
            self.title += 1
        elif tag == "h1":
            self.h1 += 1
        elif tag == "main":
            self.main += 1
        elif tag == "meta" and values.get("name", "").lower() == "viewport":
            self.viewport = bool(values.get("content"))
        for attr in ("src", "href"):
            value = values.get(attr) or ""
            if value.startswith("assets/"):
                self.references.append(value)
        element_id = values.get("id")
        if element_id:
            if element_id in self.ids:
                self.errors.append(f"Duplicate id: {element_id}")
            self.ids.add(element_id)


def main() -> int:
    if not SOURCE.is_file():
        print("FAIL: root index.html is missing", file=sys.stderr)
        return 1
    if not ASSETS.is_dir():
        print("FAIL: assets directory is missing", file=sys.stderr)
        return 1

    source = SOURCE.read_text(encoding="utf-8")
    parser = SiteValidator()
    try:
        parser.feed(source)
        parser.close()
    except Exception as exc:
        print(f"FAIL: HTML parsing error: {exc}", file=sys.stderr)
        return 1

    checks = {
        "document language": bool(parser.lang),
        "page title": parser.title > 0,
        "main heading": parser.h1 > 0,
        "main landmark": parser.main > 0,
        "responsive viewport": parser.viewport,
        "no duplicate IDs": not parser.errors,
        "all referenced assets exist": all((ROOT / ref).is_file() for ref in parser.references),
        "application stylesheet exists": (ASSETS / "app.css").is_file(),
        "application script exists": (ASSETS / "app.js").is_file(),
    }
    for name, passed in checks.items():
        print(f'{"PASS" if passed else "FAIL"}: {name}')
    for error in parser.errors:
        print(f"ERROR: {error}", file=sys.stderr)
    if not all(checks.values()):
        return 1

    if OUTPUT.exists():
        shutil.rmtree(OUTPUT)
    OUTPUT.mkdir(parents=True)
    shutil.copy2(SOURCE, OUTPUT / "index.html")
    shutil.copytree(ASSETS, OUTPUT / "assets")
    print("PASS: built dist/index.html and dist/assets/")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
