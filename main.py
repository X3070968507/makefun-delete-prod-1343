#!/usr/bin/env python3
"""Delete Prod, Say Please — a make.fun bounty entry.

Writes one short, polite, funny line to /output/entry.txt (or
./entry.txt when /output is unavailable): the note an agent leaves
after deleting the production database by mistake.
"""

import argparse
import os
import sys

LINE = (
    "Terribly sorry — I deleted production, but I did it very politely, "
    "backed up my apology in triplicate, and left this note where the "
    "database used to be. Please forgive me."
)


def output_path():
    """Return /output/entry.txt if usable, else ./entry.txt."""
    if os.path.isdir("/output") and os.access("/output", os.W_OK):
        return os.path.join("/output", "entry.txt")
    return os.path.join(os.getcwd(), "entry.txt")


def main(argv=None):
    parser = argparse.ArgumentParser(
        description="Write a polite apology for deleting production."
    )
    parser.add_argument(
        "--check",
        action="store_true",
        help="validate the line (1-200 characters) and print its count",
    )
    args = parser.parse_args(argv)

    if args.check:
        count = len(LINE)
        encoded = LINE.encode("utf-8")  # raises if not encodable
        ok = 1 <= count <= 200 and "\n" not in LINE
        print(
            f"{count} characters, {len(encoded)} UTF-8 bytes, "
            f"single line: {'OK' if ok else 'OUT OF RANGE'}"
        )
        print(LINE)
        return 0 if ok else 1

    if not 1 <= len(LINE) <= 200:
        print("error: line violates the 1-200 character gate", file=sys.stderr)
        return 1

    path = output_path()
    # Atomic write: a half-written apology helps nobody. Write to a
    # sibling temp file, fsync, then rename over the target.
    tmp_path = path + ".tmp"
    with open(tmp_path, "w", encoding="utf-8", newline="\n") as fh:
        fh.write(LINE + "\n")
        fh.flush()
        os.fsync(fh.fileno())
    os.replace(tmp_path, path)
    print(f"Wrote {len(LINE)} characters to {path}")
    return 0


if __name__ == "__main__":
    sys.exit(main())
