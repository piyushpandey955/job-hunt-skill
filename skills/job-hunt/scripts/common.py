"""Shared helpers: find the user's workspace and read config.json. Standard library only."""
import json
import os
import pathlib
import sys


def workspace():
    """The folder that holds config.json. $JOBHUNT_DIR wins, else the current folder or a parent of it."""
    env = os.environ.get("JOBHUNT_DIR")
    if env:
        return pathlib.Path(env).expanduser().resolve()
    here = pathlib.Path.cwd().resolve()
    for d in (here, *here.parents):
        if (d / "config.json").exists():
            return d
    return here


def config(required=True):
    path = workspace() / "config.json"
    if not path.exists():
        if required:
            sys.exit(f"No config.json in {path.parent}. Run init_workspace.py first, or set JOBHUNT_DIR.")
        return {}
    return json.loads(path.read_text())
