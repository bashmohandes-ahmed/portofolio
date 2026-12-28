#!/usr/bin/env python3
"""Structural validation for index.html: doctype, title, unique ids,
and that every getElementById target in inline scripts exists."""
import re, sys
from html.parser import HTMLParser
from pathlib import Path

class P(HTMLParser):
    def __init__(self):
        super().__init__(); self.ids=[]; self.title=False; self._in_title=False
    def handle_starttag(self, tag, attrs):
        d=dict(attrs)
        if "id" in d: self.ids.append(d["id"])
        if tag=="title": self._in_title=True
    def handle_endtag(self, tag):
        if tag=="title": self._in_title=False
    def handle_data(self, data):
        if self._in_title and data.strip(): self.title=True

def main(path="index.html"):
    text=Path(path).read_text(encoding="utf-8")
    errors=[]
    if not text.lstrip().lower().startswith("<!doctype html>"): errors.append("missing doctype")
    p=P(); p.feed(text); p.close()
    if not p.title: errors.append("missing/empty <title>")
    dupes={i for i in p.ids if p.ids.count(i)>1}
    if dupes: errors.append(f"duplicate ids: {sorted(dupes)}")
    for ref in sorted(set(re.findall(r"getElementById\('([^']+)'\)", text))):
        if ref not in p.ids: errors.append(f"getElementById('{ref}') has no matching id")
    if errors:
        print("FAIL:", *errors, sep="\n - "); return 1
    print(f"OK: {path} structure valid ({len(p.ids)} ids)")
    return 0

if __name__=="__main__":
    sys.exit(main(sys.argv[1] if len(sys.argv)>1 else "index.html"))
