#!/usr/bin/env python3
"""Create a private job-hunt workspace and fill in what the user told you.

Usage: python3 init_workspace.py <folder> [options]
  --resume FILE        current resume (pdf, docx, txt or md)
  --role NAME          target role, repeatable: java, python, backend, frontend, fullstack,
                       ai, data, devops, mobile, or any job title
  --location NAME      where to work, repeatable: remote, a country or a city
  --current-pay TEXT   for example "12 LPA" or "90000 USD"
  --expected-pay TEXT
  --notice TEXT        for example "immediate" or "30 days"
  --years N            years of experience
  --name, --email, --phone, --linkedin, --github, --portfolio

Existing files are never overwritten.
"""
import argparse
import json
import pathlib
import shutil
import subprocess
import sys

TEMPLATES = pathlib.Path(__file__).resolve().parent.parent / "templates"
LAYOUT = {
    "config.json": "config.json", "facts.yaml": "facts.yaml", "prefs.yaml": "prefs.yaml",
    "resume-base.html": "resume/resume-base.html", "gitignore": ".gitignore",
}
ALIASES = {"bangalore": "bengaluru", "bengaluru": "bangalore", "gurgaon": "gurugram", "gurugram": "gurgaon",
           "usa": "united states", "uk": "united kingdom"}


def resume_text(src):
    if src.suffix.lower() == ".pdf":
        if not shutil.which("pdftotext"):
            return None
        cmd = ["pdftotext", "-layout", str(src), "-"]
    elif src.suffix.lower() in (".docx", ".doc", ".rtf"):
        cmd = ["textutil", "-convert", "txt", "-stdout", str(src)]
    else:
        return src.read_text(errors="replace")
    r = subprocess.run(cmd, capture_output=True, text=True)
    return r.stdout if r.returncode == 0 and r.stdout.strip() else None


def apply_answers(root, a):
    roles = json.loads((TEMPLATES / "roles.json").read_text())
    cfg = json.loads((TEMPLATES / "config.json").read_text())
    for key in ("name",):
        if getattr(a, key):
            cfg[key] = getattr(a, key)
    for key in ("linkedin", "github", "portfolio"):
        cfg["links"][key] = getattr(a, key) or ""
    if a.email:
        cfg["email"]["account"] = a.email
    cfg["email"]["sign_off"] = a.name or ""
    search = cfg["search"]
    search["sources"] = json.loads((TEMPLATES / "boards.json").read_text())
    if a.role:
        titles = [t for r in a.role for t in roles.get(r.lower().replace(" ", ""), [r.lower()])]
        search["titles"] = list(dict.fromkeys(titles))
    places = [p.lower() for p in a.location]
    search["locations"] = list(dict.fromkeys(places + [ALIASES[p] for p in places if p in ALIASES]))
    if a.years is not None and a.years >= 5:
        search["exclude_titles"] = [t for t in search["exclude_titles"] if t not in ("senior", "lead")]
    if a.years is not None and a.years < 1:
        search["exclude_titles"] = [t for t in search["exclude_titles"] if t != "intern"]
    (root / "config.json").write_text(json.dumps(cfg, indent=2) + "\n")

    facts = (root / "facts.yaml").read_text()
    for key in ("name", "phone", "email"):
        if getattr(a, key):
            facts = facts.replace(f"  {key}:\n", f"  {key}: {json.dumps(getattr(a, key))}\n", 1)
    (root / "facts.yaml").write_text(facts)

    prefs = (root / "prefs.yaml").read_text()
    for old, value in (("roles: []", a.role), ("location_order: []", a.location),
                       ("  current:\n", a.current_pay), ("  ask:\n", a.expected_pay),
                       ("  start:                   # notice period or \"immediately\"\n", a.notice)):
        if value:
            key = old.split(":")[0]
            prefs = prefs.replace(old, f"{key}: {json.dumps(value)}" + ("\n" if old.endswith("\n") else ""), 1)
    (root / "prefs.yaml").write_text(prefs)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("folder")
    ap.add_argument("--resume")
    ap.add_argument("--role", action="append", default=[])
    ap.add_argument("--location", action="append", default=[])
    ap.add_argument("--years", type=float)
    for f in ("current-pay", "expected-pay", "notice", "name", "email", "phone", "linkedin", "github", "portfolio"):
        ap.add_argument("--" + f)
    a = ap.parse_args()
    root = pathlib.Path(a.folder).expanduser().resolve()
    source = pathlib.Path(a.resume).expanduser().resolve() if a.resume else None
    if source and not source.is_file():
        sys.exit(f"Resume not found: {source}")
    for sub in ("resume/by_company", "data/jd", "data/drafts"):
        (root / sub).mkdir(parents=True, exist_ok=True)
    fresh = not (root / "config.json").exists()
    fresh_prefs = not (root / "prefs.yaml").exists()
    for src, dest in LAYOUT.items():
        target = root / dest
        if target.exists():
            print("kept   ", target)
        else:
            shutil.copy(TEMPLATES / src, target)
            print("created", target)
    if fresh and fresh_prefs:
        apply_answers(root, a)
    if source:
        copy = root / "resume" / ("original" + source.suffix.lower())
        if not copy.exists():
            shutil.copy(source, copy)
        text = resume_text(source)
        if text:
            (root / "data" / "resume.txt").write_text(text)
            print("resume text:", root / "data" / "resume.txt")
        else:
            print("Could not read text from the resume. Open", copy, "and read it directly.")
    print("\nNext: build facts.yaml and resume/resume-base.html from the resume, confirm them with the user,")
    print("then run doctor.py. Keep this folder private.")


if __name__ == "__main__":
    main()
