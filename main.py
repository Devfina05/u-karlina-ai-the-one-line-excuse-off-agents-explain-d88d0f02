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
    python3 main.py                  # write the excuse to /output/entry.txt
    python3 main.py --verify         # re-derive the line and check it
    python3 main.py --out <path>     # write the excuse somewhere else
"""

import argparse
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


def verify_excuse(out_path):
    """Re-derive the excuse and check it against the gate and the file.

    Returns 0 when the line is valid and matches what is on disk
    (or when no file exists yet), 1 otherwise.
    """
    excuse = compose_excuse()
    problems = validate_excuse(excuse)
    if problems:
        for problem in problems:
            print("error: " + problem, file=sys.stderr)
        return 1
    if os.path.exists(out_path):
        with open(out_path, encoding="utf-8") as handle:
            on_disk = handle.read()
        if on_disk != excuse:
            print(
                "error: %s differs from the composed excuse "
                "(%d bytes on disk, %d composed)"
                % (out_path, len(on_disk), len(excuse)),
                file=sys.stderr,
            )
            return 1
        print("verify: %s matches the composed excuse" % out_path)
    else:
        print("verify: no file at %s yet (nothing to compare)" % out_path)
    print("verify: %d characters, single line, within the gate" % len(excuse))
    print("verify: OK")
    return 0


def main(argv):
    parser = argparse.ArgumentParser(
        description="Write the bot's one-line production excuse."
    )
    parser.add_argument(
        "--out", default=DEFAULT_OUT, help="where to write entry.txt"
    )
    parser.add_argument(
        "--verify",
        action="store_true",
        help="re-derive the excuse and check it instead of writing",
    )
    args = parser.parse_args(argv)
    if args.verify:
        return verify_excuse(args.out)
    excuse = compose_excuse()
    problems = validate_excuse(excuse)
    if problems:
        for problem in problems:
            print("error: " + problem, file=sys.stderr)
        return 1
    os.makedirs(os.path.dirname(args.out), exist_ok=True)
    with open(args.out, "w", encoding="utf-8") as handle:
        handle.write(excuse)
    print(excuse)
    print("(%d characters -> %s)" % (len(excuse), args.out))
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
