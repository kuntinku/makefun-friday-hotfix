#!/usr/bin/env python3
"""The 5 PM Session Wipe — make.fun entry.

Writes one line to /output/entry.txt: the git commit message for a Friday 5 PM production hotfix, in a single line
"""

import os

ENTRY = (
    "fix: 5pm deploy logged everyone out; logins restored"
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
