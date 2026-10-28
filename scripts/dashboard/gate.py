#!/usr/bin/env python3
"""Set, change or remove the dashboard's password gate.

    python3 scripts/dashboard/gate.py 'the password'   # writes sha256(SALT + password) into dashboard/js/gate.js
    python3 scripts/dashboard/gate.py --off            # empties the hash: the page opens without a password

The gate (dashboard/js/gate.js) is a curtain, not a lock: GitHub Pages serves every file whatever
the viewer typed. It keeps a pilot from casual visitors and search engines, nothing more.
"""
import hashlib
import re
import sys
from pathlib import Path

GATE = Path(__file__).resolve().parents[2] / "dashboard" / "js" / "gate.js"
SALT = "genai-at-work/"


def main(argv):
    if len(argv) != 2 or argv[1] in ("-h", "--help"):
        print(__doc__); return 2
    h = "" if argv[1] == "--off" else hashlib.sha256((SALT + argv[1]).encode()).hexdigest()
    src = GATE.read_text()
    new, n = re.subn(r'const HASH = "[0-9a-f]*";', f'const HASH = "{h}";', src, count=1)
    if n != 1:
        print("gate.js: the HASH line was not found", file=sys.stderr); return 1
    GATE.write_text(new)
    print("gate off" if not h else f"gate on (hash {h[:12]}…)")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
