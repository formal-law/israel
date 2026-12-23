#!/usr/bin/env python3
"""Build ../lawbook-israel from publications/.

With no arguments, check that publications/ gives exactly the released history.
With --edition "what changed", make the rebuilt history the local main branch
and add an entry to the branch `editions`. Nothing is pushed.

An entry of `editions` has two parents, the entry before it and the new tip of
main. So every history that was ever released stays reachable, and
`git log --first-parent editions` lists them.
"""
import argparse
from datetime import datetime
import json
import os
import re
import subprocess

from history import BOOK, PIN, ROOT, publications, require
from register_adapter import recording, verified_history

NEXT = "refs/rebuild/next"
EDITIONS = "refs/heads/editions"


def git(*args, **options):
    return subprocess.run(["git", "-C", BOOK, *args], check=True, stdout=subprocess.PIPE, **options).stdout.decode().strip()


def build(events):
    """One commit per publication. The same input always gives the same commit IDs."""
    stream = [f"reset {NEXT}\n".encode()]
    for info, message, files in events:
        name, email, recorded = recording(info)
        moment = datetime.fromisoformat(recorded)
        who = f"{name} <{email}> {int(moment.timestamp())} {moment:%z}"
        stream.append(f"\ncommit {NEXT}\nauthor {who}\ncommitter {who}\ndata {len(message)}\n".encode() + message)
        for path, body in files.items():
            quoted = json.dumps(path.as_posix(), ensure_ascii=False)
            stream.append(f"\nM 100644 inline {quoted}\ndata {len(body)}\n".encode() + body)
    git("fast-import", "--quiet", "--force", "--date-format=raw", input=b"".join(stream) + b"\n")
    tip = git("rev-parse", NEXT)
    verified_history(BOOK, events, tip)
    return tip


def entry(tip, parents, message):
    name, email, _ = recording({"recorded": None})
    env = {**os.environ, **{f"GIT_{role}_{key}": value for role in ("AUTHOR", "COMMITTER")
                            for key, value in (("NAME", name), ("EMAIL", email))}}
    return git("commit-tree", tip + "^{tree}", *[x for p in parents for x in ("-p", p)], "-m", message, env=env)


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--edition", metavar="MESSAGE", help="release the rebuilt history locally")
    args = parser.parse_args()
    try:
        tip = build(publications())
        if tip == PIN:
            print(f"publications/ gives the released history, {PIN}")
            return
        if args.edition is None:
            raise SystemExit(f"publications/ gives {tip}, and the release is {PIN}")
        require(git("branch", "--show-current") == "main" and not git("status", "--porcelain"), "Expected a clean main branch")
        require(git("rev-parse", "main") == PIN, "main is not the released history")
        known = git("for-each-ref", "--format=%(objectname)", EDITIONS)
        known = known or entry(PIN, [PIN], "The history before editions were recorded")
        require(git("rev-parse", known + "^{tree}") == git("rev-parse", PIN + "^{tree}"), "The last edition is not the released history")
        git("update-ref", EDITIONS, entry(tip, [known, tip], args.edition))
        git("reset", "--quiet", "--keep", tip)
        source = ROOT / "tools/history.py"
        source.write_text(re.sub(r'^PIN = ".*"$', f'PIN = "{tip}"', source.read_text(), flags=re.M))
        print(f"main is now {tip}. Commit this repository, run the tests, then push both branches:\n"
              f"git -C ../lawbook-israel push --atomic --force-with-lease=main:{PIN} origin main editions")
    finally:
        git("update-ref", "-d", NEXT)


if __name__ == "__main__":
    main()
