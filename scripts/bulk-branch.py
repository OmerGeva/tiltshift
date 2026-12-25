"""Combine pinned PR heads in a new worktree, preserving each PR's ancestry."""
import argparse
import json
import re
import subprocess
from pathlib import Path


def git(*args):
    return subprocess.check_output(["git", *args], text=True).strip()


def assemble(path, branch, pulls):
    if path.exists() or len(set(pulls)) != len(pulls) or not pulls:
        raise ValueError("Use a new directory and distinct PR numbers")
    pins = []
    for number in pulls:
        pr = json.loads(subprocess.check_output(["gh", "pr", "view", str(number), "--json",
                                                 "state,baseRefName,headRefOid"]))
        if pr["state"] != "OPEN" or pr["baseRefName"] != "main" or not re.fullmatch("[a-f0-9]{40}", pr["headRefOid"]):
            raise ValueError(f"PR {number} must be open against main")
        pins.append((number, pr["headRefOid"]))
    git("fetch", "--quiet", "origin", "main", *(f"refs/pull/{n}/head:refs/remotes/origin/bulk-pr-{n}" for n,_ in pins))
    base = tip = git("rev-parse", "origin/main")
    for number, head in pins:
        if git("rev-parse", f"origin/bulk-pr-{number}") != head:
            raise ValueError(f"PR {number} changed during preparation")
        tree = git("merge-tree", "--write-tree", tip, head)
        tip = git("commit-tree", tree, "-p", tip, "-p", head, "-m", f"Include reviewed snapshot of PR #{number}")
    git("worktree", "add", "-b", branch, str(path), tip)
    print(json.dumps(dict(base=base, head=tip, pulls=dict(pins)), indent=2))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("worktree", type=Path)
    parser.add_argument("branch")
    parser.add_argument("pulls", nargs="+", type=int)
    args = parser.parse_args()
    assemble(args.worktree, args.branch, args.pulls)
