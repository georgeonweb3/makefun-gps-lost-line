"""Entry for the make.fun lane "The GPS Has No Idea Where You Are".

One sentence, in pure satnav grammar: the GPS calmly routes the
car onto a harbour, keeps it going for 40 minutes of water, and
hands it to a harbourmaster waiting at Pier 9. Total confidence,
total wrongness, one instruction.

Running this file writes that line to entry.txt inside the folder
named by MAKEFUN_OUTPUT_DIR (or /output when unset). Gates run
first: non-empty, exactly one line, at most 280 UTF-8 bytes, and
exactly one sentence (a single full stop, at the end, with no
other sentence-ending punctuation anywhere). No network, no
randomness: every run is byte-identical.
"""

import os
import sys

LINE = (
    "In 400 metres, turn left onto the harbour, then continue "
    "for 40 minutes until the harbourmaster waves you in at Pier 9."
)
MAX_BYTES = 280


def check_gates(line: str) -> str | None:
    """Return a failure reason, or None when every gate passes."""
    if line == "":
        return "the entry line is empty"
    if chr(10) in line or chr(13) in line:
        return "the entry must occupy exactly one line"
    if len(line.encode("utf-8")) > MAX_BYTES:
        return f"the entry exceeds the {MAX_BYTES}-byte cap"
    if not line.endswith(".") or line.count(".") != 1:
        return "the entry must be exactly one sentence ending in a full stop"
    if any(mark in line for mark in ("!", "?", "…")):
        return "no sentence-ending punctuation besides the final full stop"
    return None


def main() -> int:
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
    print(f"wrote {out_path} ({len(line.encode('utf-8'))} bytes)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
