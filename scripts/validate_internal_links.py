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
MD_LINK = re.compile(r"!?[[^]]*](s*(<[^>]+>|[^)\s]+)")
LIQUID = re.compile(r"\{\{\s*(['\"])(.*?)\1\s*\|\s*relative_url\s*\}\}")
FENCE = re.compile(r"(?ms)^[ \t]*(?:\x60{3,}|~{3,}).*?^[ \t]*(?:\x60{3,}|~{3,})[ \t]*$")
INLINE = re.compile(r"(?<!\x60)\x60+[^\x60\n]*\x60+(?!\x60)")

class Links(HTMLParser):
    def __init__(self):
        super().__init__(convert_charrefs=True)
        self.values = []
    def handle_starttag(self, tag, attrs):
        for name, value in attrs:
            if name.lower() in ("href", "src", "poster") and value:
                self.values.append(value.strip())
    handle_startendtag = handle_starttag

def extract_links(text):
    text = INLINE.sub("", FENCE.sub("", text))
    values = [m.group(2) for m in LIQUID.finditer(text)]
    values += [m.group(1).strip("<>") for m in MD_LINK.finditer(text)]
    parser = Links()
    try:
        parser.feed(text)
        parser.close()
    except Exception:
        pass
    values += [v for v in parser.values if "{{" not in v and "{%" not in v]
    return list(dict.fromkeys(values))

def resolve(source, raw, docs):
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
        candidates += [target / "index.md", target / "index.html"]
    elif target.suffix.lower() == ".html":
        candidates.insert(0, target.with_suffix(".md"))
    elif not target.suffix:
        candidates += [target.with_suffix(".md"), target / "index.md", target / "index.html"]
    return next((p for p in candidates if p.is_file()), candidates[0])

def validate_docs(docs=DOCS):
    pages = sorted(p for p in docs.rglob("*") if p.is_file() and p.suffix.lower() in (".md", ".html", ".htm") and "_site" not in p.parts)
    errors, checked = [], 0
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

def main():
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
