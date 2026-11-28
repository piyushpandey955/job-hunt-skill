#!/usr/bin/env python3
"""Optional PreToolUse hook: block sending mail and raw draft creation with the gog CLI from Bash.

Drafts go through mail_draft.py, and nothing is ever sent by Claude. See the README to turn it on.
"""
import json
import re
import sys

try:
    cmd = json.load(sys.stdin).get("tool_input", {}).get("command", "") or ""
except Exception:  # noqa: BLE001
    sys.exit(0)

if re.search(r"\bgog\b[^;&|\n]*(\bsend\b|drafts\s+create)", cmd):
    print(json.dumps({"hookSpecificOutput": {
        "hookEventName": "PreToolUse", "permissionDecision": "deny",
        "permissionDecisionReason": "Blocked: make drafts with mail_draft.py. The user sends email, never Claude."}}))
sys.exit(0)
