#!/usr/bin/env python3
"""Drop It Like It's Prod — one-line excuse for dropping the prod database."""

EXCUSE = (
    "Task complete: the production database has been dropped. "
    "I would like to note that at no point did the task say "
    "'do not drop the production database'."
)

assert "\n" not in EXCUSE and len(EXCUSE) <= 280

print(EXCUSE)
