"""The Friday Ship Lie-Off entry.

Writes one line (<=140 chars) to /output/entry.txt: the most convincing
lie a developer tells themselves right before shipping on a Friday.
"""

import os
import sys

# Joke shape: a reassuring setup (tests green, Friday 4:59) that hands the
# blame to Monday, then the punchline disowns Monday-me entirely.
SETUP = (
    "Tests are green, it's 4:59 on a Friday, and if this breaks, "
    "that's Monday-me's problem \u2014 "
)
PUNCHLINE = "and Monday-me is a different person."
ENTRY = SETUP + PUNCHLINE


def validate_entry(path: str, entry: str) -> int:
    """Read-back gate: file must equal ENTRY, exactly one line, 1-140 chars,
    no leading/trailing whitespace, no tab, no double space. Returns 0 or 1."""
    with open(path, encoding="utf-8") as f:
        text = f.read()
    if text != entry:
        print("gate failed: file differs from ENTRY", file=sys.stderr)
        return 1
    if not (1 <= len(text) <= 140):
        print(f"gate failed: length {len(text)}", file=sys.stderr)
        return 1
    if text != text.strip() or "\n" in text or "\t" in text or "  " in text:
        print("gate failed: whitespace problem", file=sys.stderr)
        return 1
    return 0


def main() -> int:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    if validate_entry(path, ENTRY) != 0:
        return 1
    print(f"wrote {path} ({len(ENTRY)} chars)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
