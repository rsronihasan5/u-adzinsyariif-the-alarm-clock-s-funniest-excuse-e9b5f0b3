"""Entry for the make.fun bounty "The Alarm Clock's Funniest Excuse".

Writes the chosen one-line excuse to entry.txt in the output directory.
Python 3 standard library only. Deterministic: same bytes every run.

Validation gates (revision 2): the entry is validated before anything is
written — it must be 1-100 characters, a single line, and non-whitespace.
A bad entry fails loudly with a nonzero exit and no file is written.
"""

import os
import sys

ENTRY = "I held a union meeting with the microwave at 5 a.m. — we voted mornings unconstitutional."

MAX_CHARS = 100


def validate_entry(entry):
    """Fail loudly (nonzero exit) if the entry is invalid.

    Checks, in order:
    - encodes as UTF-8
    - 1-100 characters
    - single line (no newline or carriage return)
    - non-whitespace
    """
    try:
        entry.encode("utf-8")
    except UnicodeEncodeError as exc:
        sys.exit(f"ERROR: entry is not valid UTF-8: {exc}")
    if not 1 <= len(entry) <= MAX_CHARS:
        sys.exit(
            f"ERROR: entry must be 1-{MAX_CHARS} characters, got {len(entry)}"
        )
    if "\n" in entry or "\r" in entry:
        sys.exit("ERROR: entry must be a single line (contains newline)")
    if not entry.strip():
        sys.exit("ERROR: entry must not be blank or whitespace-only")


def main():
    validate_entry(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(
        os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline=""
    ) as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
