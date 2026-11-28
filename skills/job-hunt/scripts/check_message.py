#!/usr/bin/env python3
"""Check a LinkedIn note or message before it is shown to the user.

Usage: python3 check_message.py message.txt [--note]
Rules: a connection note is 300 characters or fewer, a message 1,900 or fewer, no em or en dashes,
no LinkedIn profile URL, and a message ends with the portfolio URL if one is in config.json.
"""
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import config  # noqa: E402


def check(text, is_note, portfolio=""):
    problems = []
    if "linkedin.com/in/" in text.lower():
        problems.append("has a LinkedIn profile URL")
    if "—" in text or "–" in text:
        problems.append("has an em or en dash")
    limit = 300 if is_note else 1900
    if len(text) > limit:
        problems.append(f"{len(text)} characters, limit {limit}")
    if not is_note and portfolio and not text.rstrip("/").endswith(portfolio.rstrip("/")):
        problems.append("does not end with the portfolio URL")
    return problems


def main():
    if len(sys.argv) < 2:
        sys.exit(__doc__)
    text = pathlib.Path(sys.argv[1]).read_text().strip()
    problems = check(text, "--note" in sys.argv, config(required=False).get("links", {}).get("portfolio", ""))
    print(f"{len(text)} characters")
    if problems:
        print("PROBLEMS: " + "; ".join(problems))
        sys.exit(1)
    print("OK")


if __name__ == "__main__":
    main()
