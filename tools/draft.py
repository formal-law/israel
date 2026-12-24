#!/usr/bin/env python3
"""Ask the engine about rules that are not released yet.

    draft.py ask tests/ID/NAME.parts 'conclusion(args)'

Runs any command of `law` on a manifest, and reads each published law from publications/ instead of ../lawbook-israel.
"""
from pathlib import Path
import subprocess
import sys
from tempfile import TemporaryDirectory

from test import LAW, drafted, latest, redirect


def main():
    if len(sys.argv) < 3:
        sys.exit(__doc__)
    command, manifest, *rest = sys.argv[1:]
    laws = latest()
    with TemporaryDirectory() as folder:
        book = redirect(Path(manifest).resolve(), folder, lambda path: drafted(path, laws))
        sys.exit(subprocess.run([LAW, command, book, *rest]).returncode)


if __name__ == "__main__":
    main()
