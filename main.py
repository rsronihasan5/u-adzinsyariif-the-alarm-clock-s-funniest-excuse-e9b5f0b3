"""Entry for the make.fun bounty "The Alarm Clock's Funniest Excuse".

Writes the chosen one-line excuse to entry.txt in the output directory.
Python 3 standard library only. Deterministic: same bytes every run.
"""

import os

ENTRY = "I held a union meeting with the microwave at 5 a.m. — we voted mornings unconstitutional."


def main():
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
