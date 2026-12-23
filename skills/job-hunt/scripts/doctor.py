#!/usr/bin/env python3
"""Check that this Mac and workspace are ready. Run from the workspace. Exit code 1 if something required fails."""
import json
import pathlib
import platform
import shutil
import subprocess
import sys

sys.path.insert(0, str(pathlib.Path(__file__).resolve().parent))
from common import workspace  # noqa: E402

failed = False


def check(ok, what, fix, required=True):
    global failed
    failed = failed or (required and not ok)
    print(("ok   " if ok else "FAIL " if required else "warn ") + what + ("" if ok else f"  ->  {fix}"))


def chrome_js():
    script = """if application "Google Chrome" is not running then return "closed"
tell application "Google Chrome"
  if (count of windows) is 0 then return "closed"
  return execute (active tab of front window) javascript "'on'"
end tell"""
    try:
        r = subprocess.run(["osascript", "-e", script], capture_output=True, text=True, timeout=30)
    except (OSError, subprocess.TimeoutExpired):
        return "off"
    return r.stdout.strip() if r.returncode == 0 else "off"


def main():
    check(platform.system() == "Darwin", "macOS", "the browser scripts need macOS")
    check(sys.version_info >= (3, 9), "Python 3.9 or newer", "install a newer python3")
    check(pathlib.Path("/Applications/Google Chrome.app").exists(), "Google Chrome", "install Google Chrome")
    check(bool(shutil.which("pdfinfo") and shutil.which("pdftotext")), "poppler", "brew install poppler")
    check(bool(shutil.which("curl")), "curl", "install curl")
    if platform.system() == "Darwin":
        state = chrome_js()
        check(state == "on", "Chrome lets the terminal fill forms",
              "open a Chrome window and run doctor again" if state == "closed"
              else "Chrome menu: View > Developer > Allow JavaScript from Apple Events, and allow the macOS prompt")
    root = workspace()
    cfg_path = root / "config.json"
    check(cfg_path.exists(), f"workspace at {root}", "run init_workspace.py")
    if cfg_path.exists():
        cfg = json.loads(cfg_path.read_text())
        check(cfg.get("name") not in (None, "", "Your Full Name"), "name set", "set name in config.json")
        check(bool(cfg.get("search", {}).get("titles")), "target titles set", "set search.titles")
        check(bool(cfg.get("search", {}).get("locations")), "target locations set", "set search.locations")
        base = root / "resume" / "resume-base.html"
        check(base.exists() and "{{" not in base.read_text(), "base resume written",
              "build resume/resume-base.html from the user's resume")
        facts = root / "facts.yaml"
        check(facts.exists() and "status: confirmed" in facts.read_text().replace("# status: confirmed", "")
              and "id: example_scale" not in facts.read_text(), "facts confirmed",
              "fill facts.yaml and confirm the numbers with the user")
        check(bool(shutil.which("gog")), "gog for Gmail drafts",
              "optional: a Gmail connector in Claude also works, else drafts are saved as .eml files", False)
    sys.exit(1 if failed else 0)


if __name__ == "__main__":
    main()
