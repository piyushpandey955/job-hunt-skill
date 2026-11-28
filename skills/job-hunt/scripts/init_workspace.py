#!/usr/bin/env python3
"""Create a private job-hunt workspace from the templates. Existing files are never overwritten.

Usage: python3 init_workspace.py <folder>
"""
import pathlib
import shutil
import sys

TEMPLATES = pathlib.Path(__file__).resolve().parent.parent / "templates"
LAYOUT = {
    "config.json": "config.json", "facts.yaml": "facts.yaml", "prefs.yaml": "prefs.yaml",
    "resume-base.html": "resume/resume-base.html", "gitignore": ".gitignore",
}


def main():
    if len(sys.argv) != 2:
        sys.exit(__doc__)
    root = pathlib.Path(sys.argv[1]).expanduser().resolve()
    for sub in ("resume/by_company", "data/jd", "data/drafts"):
        (root / sub).mkdir(parents=True, exist_ok=True)
    for src, dest in LAYOUT.items():
        target = root / dest
        if target.exists():
            print("kept   ", target)
        else:
            shutil.copy(TEMPLATES / src, target)
            print("created", target)
    print("\nNext: fill config.json, facts.yaml and prefs.yaml. Keep this folder private.")


if __name__ == "__main__":
    main()
