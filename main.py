"""Entry for the make.fun lane "The GPS has no idea where you are".

The joke: the satnav has filed the driver's car as a ferry, spent
40 minutes issuing harbour directions, and left a harbourmaster
standing on Pier 9 waiting for a boat that is actually a hatchback.

Running this file writes that single line to entry.txt inside the
folder named by MAKEFUN_OUTPUT_DIR (or /output when unset). Three
gates run first: the line must be non-empty, must fit on one line,
and must stay within the 160-character cap. No network, no random
choices: every run produces byte-identical output.
"""

import os
import sys

LINE = "I have you down as a ferry: 40 minutes of harbour directions, and the harbourmaster is waiting at Pier 9."
# 105 chars: setup (filed as a ferry) -> turn (40 minutes of harbour
# directions) -> payoff (harbourmaster waiting at Pier 9). Cap 160 assumed.
MAX_CHARS = 160


def check_gates(line: str) -> str | None:
    """Return a failure reason, or None when every gate passes."""
    if line == "":
        return "the entry line is empty"
    if chr(10) in line or chr(13) in line:
        return "the entry must occupy exactly one line"
    if len(line) > MAX_CHARS:
        return f"the entry runs to {len(line)} characters, over the {MAX_CHARS} cap"
    return None


def main() -> int:
    # Collapse any stray spacing so the file holds one clean line.
    line = " ".join(LINE.split())
    problem = check_gates(line)
    if problem is not None:
        print(f"gate failed: {problem}", file=sys.stderr)
        return 1
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    out_path = os.path.join(out_dir, "entry.txt")
    with open(out_path, "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(f"wrote {out_path} ({len(line)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
