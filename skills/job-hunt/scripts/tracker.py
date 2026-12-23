#!/usr/bin/env python3
"""Keep the application log in data/applications.json and show what is due.

Usage:
  tracker.py add --company X --title Y [--url U] [--status filled|submitted|...] [--note N]
                 [--experience "2+ years"]
  tracker.py set <company> <status> [--title T] [--note N]
  tracker.py done <company> <5|12> [--title T]   mark a follow-up as handled
  tracker.py email <company> sent|drafted|none [--to ADDRESS] [--note N] [--title T]
                                                 for none, --note says why no email was sent
  tracker.py due                                 follow-ups due today or earlier
  tracker.py seen <company>                      check before applying
  tracker.py list
Follow-up dates are day 5 and day 12 after the status first becomes submitted or sent.
"""
import argparse
import datetime
import json
import pathlib
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import workspace  # noqa: E402
from dashboard import build  # noqa: E402

STATUSES = ["filled", "submitted", "sent", "replied", "interview", "offer", "rejected", "skipped"]


def stamp(row):
    today = datetime.date.today()
    row["updated"] = today.isoformat()
    if row["status"] in ("submitted", "sent") and "applied" not in row:
        row["applied"] = today.isoformat()
        row["followups"] = {str(n): (today + datetime.timedelta(days=n)).isoformat() for n in (5, 12)}


def show(r):
    print(f"{r['company']} | {r['title']} | {r['status']} | {r['updated']}")


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest="cmd", required=True)
    add = sub.add_parser("add")
    add.add_argument("--company", required=True)
    add.add_argument("--title", required=True)
    add.add_argument("--url", default="")
    add.add_argument("--status", choices=STATUSES, default="filled")
    add.add_argument("--note", default="")
    add.add_argument("--experience", default="")
    ml = sub.add_parser("email")
    ml.add_argument("company")
    ml.add_argument("state", choices=["sent", "drafted", "none"])
    ml.add_argument("--to", default="")
    ml.add_argument("--note", default="")
    ml.add_argument("--title")
    st = sub.add_parser("set")
    st.add_argument("company")
    st.add_argument("status", choices=STATUSES)
    st.add_argument("--title")
    st.add_argument("--note")
    done = sub.add_parser("done")
    done.add_argument("company")
    done.add_argument("day", choices=["5", "12"])
    done.add_argument("--title")
    sub.add_parser("seen").add_argument("company")
    sub.add_parser("due")
    sub.add_parser("list")
    a = ap.parse_args()

    path = workspace() / "data" / "applications.json"
    rows = json.loads(path.read_text()) if path.exists() else []

    if a.cmd == "add":
        row = {k: getattr(a, k) for k in ("company", "title", "url", "status", "note", "experience")}
        stamp(row)
        rows.append(row)
        show(row)
    elif a.cmd in ("set", "done", "email"):
        hits = [r for r in rows if r["company"].lower() == a.company.lower()
                and (not a.title or a.title.lower() in r["title"].lower())]
        if len(hits) != 1:
            sys.exit(f"{len(hits)} rows match. Narrow it with --title: " + "; ".join(r["title"] for r in hits))
        row = hits[0]
        if a.cmd == "set":
            row["status"] = a.status
            if a.note is not None:
                row["note"] = a.note
            stamp(row)
        elif a.cmd == "email":
            if a.state == "none" and not a.note:
                sys.exit("Say why no email was sent, with --note.")
            row["email"] = {"status": a.state, "to": a.to, "note": a.note}
            if a.state == "sent":
                row["email"]["date"] = datetime.date.today().isoformat()
        else:
            row.get("followups", {}).pop(a.day, None)
            row.setdefault("followups_done", []).append(a.day)
        show(row)
    elif a.cmd == "seen":
        hits = [r for r in rows if r["company"].lower() == a.company.lower()]
        for r in hits:
            show(r)
        if not hits:
            print("not seen")
        return
    elif a.cmd == "due":
        today = datetime.date.today().isoformat()
        due = [(day, date, r) for r in rows if r["status"] in ("submitted", "sent")
               for day, date in r.get("followups", {}).items() if date <= today]
        for day, date, r in due:
            print(f"day {day} follow-up | {r['company']} | {r['title']} | due {date}")
        if not due:
            print("nothing due")
        return
    else:
        for r in rows:
            show(r)
        return
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(rows, indent=1, ensure_ascii=False))
    build(workspace(), rows)


if __name__ == "__main__":
    main()
