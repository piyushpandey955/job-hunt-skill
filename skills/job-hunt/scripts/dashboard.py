#!/usr/bin/env python3
"""Build dashboard.html, a one page ledger of every application, from data/applications.json.

Usage: python3 dashboard.py [--open]
The page is a single local file. It loads nothing from the internet. tracker.py rebuilds it after every change.
"""
import datetime
import json
import pathlib
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import workspace  # noqa: E402

TEMPLATE = pathlib.Path(__file__).resolve().parent.parent / "templates" / "dashboard.html"
KEYS = ("company", "title", "url", "status", "experience", "applied", "updated", "email")


def build(root, rows):
    data = json.dumps([{k: r[k] for k in KEYS if r.get(k)} for r in rows], ensure_ascii=False)
    page = TEMPLATE.read_text().replace("__DATE__", datetime.date.today().isoformat())
    out = root / "dashboard.html"
    out.write_text(page.replace("__DATA__", data.replace("<", "\\u003c")))
    return out


def main():
    root = workspace()
    log = root / "data" / "applications.json"
    out = build(root, json.loads(log.read_text()) if log.exists() else [])
    print(out)
    if "--open" in sys.argv[1:]:
        subprocess.run(["open", str(out)], check=False)


if __name__ == "__main__":
    main()
