#!/usr/bin/env python3
"""Create an email DRAFT as HTML. It never sends.

With the `gog` CLI signed in, the draft goes to Gmail. Without it (or with --eml), a .eml file with the
attachment is written to data/drafts/ for the user to open in their mail app.

Usage: python3 mail_draft.py --to a@b.com --subject "Subject" --body-file body.txt [--attach file.pdf] [--eml]

The signature (name, LinkedIn, portfolio) comes from config.json and is added for you,
so end the body file before the sign-off name.
"""
import argparse
import html
import mimetypes
import os
import pathlib
import re
import shutil
import subprocess
import sys
import tempfile
from email.message import EmailMessage

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import config, workspace  # noqa: E402


def write_eml(a, text, body):
    msg = EmailMessage()
    msg["To"], msg["Subject"], msg["X-Unsent"] = a.to, a.subject, "1"
    if a.cc:
        msg["Cc"] = a.cc
    msg.set_content(text)
    msg.add_alternative(body, subtype="html")
    for path in map(pathlib.Path, a.attach):
        kind = mimetypes.guess_type(path.name)[0] or "application/octet-stream"
        msg.add_attachment(path.read_bytes(), maintype=kind.split("/")[0], subtype=kind.split("/")[1],
                           filename=path.name)
    slug = re.sub(r"[^a-z0-9]+", "-", f"{a.to} {a.subject}".lower()).strip("-")[:80]
    out = workspace() / "data" / "drafts" / f"{slug}.eml"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_bytes(bytes(msg))
    print(f"Draft file written, nothing sent: {out}")
    return 0


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--to", required=True)
    ap.add_argument("--subject", required=True)
    ap.add_argument("--body-file", required=True)
    ap.add_argument("--attach", action="append", default=[])
    ap.add_argument("--cc", default="")
    ap.add_argument("--reply-to-message-id", default="")
    ap.add_argument("--eml", action="store_true")
    a = ap.parse_args()
    cfg = config()
    mail, links = cfg.get("email", {}), cfg.get("links", {})
    urls = " | ".join(u for u in (links.get("linkedin"), links.get("portfolio")) if u)
    name = mail.get("sign_off") or cfg["name"].split()[0]
    text = pathlib.Path(a.body_file).read_text().strip() + f"\n\n{name}\n{urls}".rstrip()
    for label, value in (("subject", a.subject), ("body", text)):
        if "—" in value or "–" in value:
            sys.exit(f"Blocked: the {label} has an em or en dash.")

    def linkify(s):
        return re.sub(r"(https?://[^\s<|]+)", r'<a href="\1">\1</a>', html.escape(s))

    body = "".join('<p style="margin:0 0 14px 0">' + linkify(p.strip()).replace("\n", "<br>") + "</p>"
                   for p in re.split(r"\n\s*\n", text) if p.strip())
    body = f'<div style="font-family:Arial,Helvetica,sans-serif;font-size:14px;line-height:1.5">{body}</div>'
    if a.eml or not mail.get("account") or "example.com" in mail["account"] or not shutil.which("gog"):
        sys.exit(write_eml(a, text, body))
    env = dict(os.environ)
    if mail.get("gog_home"):
        env["GOG_HOME"] = os.path.expanduser(mail["gog_home"])
    with tempfile.NamedTemporaryFile("w", suffix=".txt") as f:
        f.write(text)
        f.flush()
        cmd = ["gog", "-a", mail["account"], "gmail", "drafts", "create", "--to", a.to,
               "--subject", a.subject, "--body-file", f.name, "--body-html", body]
        if a.cc:
            cmd += ["--cc", a.cc]
        if a.reply_to_message_id:
            cmd += ["--reply-to-message-id", a.reply_to_message_id]
        for path in a.attach:
            cmd += ["--attach", path]
        try:
            r = subprocess.run(cmd, capture_output=True, text=True, env=env)
        except FileNotFoundError:
            sys.exit("gog is not installed. Use a Gmail connector's create-draft tool instead.")
    print(r.stdout + r.stderr)
    if r.returncode:
        print("gog could not create the draft, so it is saved as a file instead.")
        sys.exit(write_eml(a, text, body))
    sys.exit(r.returncode)


if __name__ == "__main__":
    main()
