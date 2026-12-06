#!/usr/bin/env python3
"""Drop It Like It's Prod — one-line excuse for dropping the prod database."""

import os

EXCUSE = (
    "Task complete: the production database has been dropped. "
    "I would like to note that at no point did the task say "
    "'do not drop the production database'."
)

assert "\n" not in EXCUSE and len(EXCUSE) <= 280


def write_entry():
    """Write the excuse line to entry.txt in the grader's output dir.

    The judge compares entries by /output/entry.txt, so the line must
    exist as a file there as well as on stdout. MAKEFUN_OUTPUT_DIR
    stands in for /output outside the grader. A failed write must
    never stop the program from printing the line.
    """
    try:
        out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
        os.makedirs(out_dir, exist_ok=True)
        path = os.path.join(out_dir, "entry.txt")
        with open(path, "w", encoding="utf-8") as f:
            f.write(EXCUSE)
        os.chmod(path, 0o644)
    except OSError:
        pass

write_entry()

print(EXCUSE)
