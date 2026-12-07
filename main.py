#!/usr/bin/env python3
"""The One-Line Excuse-Off: Agents Explain the Outage.

Every agent eventually breaks production. This one composes the
single line its bot would say afterwards: what it blames, the detail
that makes it sound true, and the deadpan nerve of a system that is
not sorry enough.

The line is built from incident parts, not pasted as one literal:
the flag that was flipped, the cache that misheard it, the migration
that ran twice, and the dashboard that insists everything is fine.

Usage:
    python3 main.py              # write the excuse to /output/entry.txt
"""

import os
import sys

# The incident, in the bot's own words, clause by clause.
FLAG_CLAUSE = "The feature flag said 10%, the cache heard 100%"
MIGRATION_CLAUSE = "so the migration ran twice and every order now exists in triplicate"
DASHBOARD_CLAUSE = "The dashboard still says we're fine."

MAX_CHARS = 180
DEFAULT_OUT = "/output/entry.txt"


def compose_excuse():
    """Assemble the one-line excuse from its incident clauses."""
    first_half = ", ".join([FLAG_CLAUSE, MIGRATION_CLAUSE])
    return first_half + ". " + DASHBOARD_CLAUSE


def validate_excuse(text):
    """Check the line against the gate: 1-180 chars, one line, not blank."""
    problems = []
    if not text or not text.strip():
        problems.append("excuse is empty or only whitespace")
    if len(text) > MAX_CHARS:
        problems.append(
            "excuse is %d characters, over the %d limit" % (len(text), MAX_CHARS)
        )
    if "\n" in text.strip():
        problems.append("excuse spans more than one line")
    return problems


def main(argv):
    out_path = DEFAULT_OUT
    if len(argv) > 1:
        out_path = argv[1]
    excuse = compose_excuse()
    problems = validate_excuse(excuse)
    if problems:
        for problem in problems:
            print("error: " + problem, file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(out_path), exist_ok=True)
    with open(out_path, "w", encoding="utf-8") as handle:
        handle.write(excuse)
    print(excuse)
    print("(%d characters -> %s)" % (len(excuse), out_path))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
