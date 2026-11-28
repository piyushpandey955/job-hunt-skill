#!/usr/bin/env python3
"""Print a resume HTML file to PDF with headless Chrome, then check it.

Usage: python3 render_resume.py resume.html out.pdf [--base resume/resume-base.html]

Checks (config.json, key "resume"): page count, banned phrases, required phrases, leftover placeholders,
no em or en dashes, and with --base, the same set of links as the base resume.
Needs poppler (pdfinfo, pdftotext).
"""
import argparse
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import config  # noqa: E402

CHROME_PATHS = ["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome",
                "google-chrome", "chromium", "chromium-browser"]


def find_chrome():
    for c in [os.environ.get("CHROME_BIN"), *CHROME_PATHS]:
        if c and (os.path.exists(c) or shutil.which(c)):
            return c
    sys.exit("Chrome not found. Set CHROME_BIN to its path.")


def run(*cmd):
    return subprocess.run(cmd, capture_output=True, text=True, check=True).stdout


def render(html, pdf):
    pdf.parent.mkdir(parents=True, exist_ok=True)
    pdf.unlink(missing_ok=True)  # an old file must not pass the checks if printing fails
    subprocess.run([find_chrome(), "--headless", "--disable-gpu", "--no-pdf-header-footer",
                    f"--print-to-pdf={pdf}", html.as_uri()], capture_output=True, timeout=90)
    if not pdf.exists():
        sys.exit("Chrome did not write the PDF.")


def links(pdf):
    return set(re.findall(r"(?:https?|mailto):\S+", run("pdfinfo", "-url", str(pdf))))


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("html")
    ap.add_argument("pdf")
    ap.add_argument("--base")
    a = ap.parse_args()
    for tool in ("pdfinfo", "pdftotext"):
        if not shutil.which(tool):
            sys.exit(f"{tool} not found. Install poppler (macOS: brew install poppler).")
    rules = config(required=False).get("resume", {})
    html, pdf = pathlib.Path(a.html).resolve(), pathlib.Path(a.pdf).resolve()
    render(html, pdf)
    problems = []
    pages = int(re.search(r"Pages:\s+(\d+)", run("pdfinfo", str(pdf))).group(1))
    if pages > rules.get("max_pages", 1):
        problems.append(f"{pages} pages, limit {rules.get('max_pages', 1)}")
    text = " ".join(run("pdftotext", str(pdf), "-").split()).lower()
    if "{{" in text:
        problems.append("template placeholders are still in the text")
    problems += [f"banned phrase: {p}" for p in rules.get("banned_phrases", []) if p.lower() in text]
    problems += [f"missing required phrase: {p}" for p in rules.get("required_phrases", []) if p.lower() not in text]
    if "—" in text or "–" in text:
        problems.append("has an em or en dash")
    if a.base:
        with tempfile.TemporaryDirectory() as d:
            base_pdf = pathlib.Path(d) / "base.pdf"
            render(pathlib.Path(a.base).resolve(), base_pdf)
            want, got = links(base_pdf), links(pdf)
        if want != got:
            problems.append(f"links differ from the base. Missing: {sorted(want - got)} Extra: {sorted(got - want)}")
    print(pdf)
    if problems:
        print("PROBLEMS:\n- " + "\n- ".join(problems))
        sys.exit(1)
    print("OK")


if __name__ == "__main__":
    main()
