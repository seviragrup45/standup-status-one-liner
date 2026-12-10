"""Standup Status: The AI Agent One-Liner — make.fun bounty entry.

An AI agent's daily standup status, written in the agent's own voice:
what it shipped, what it is working on, and what is blocking it —
with a punchline. The program writes that single line to
/output/entry.txt, byte-identical on every run.

Gate (checked before writing): UTF-8 text, 1-160 characters,
not only whitespace, no hashtags, no filler.
"""

import os
import sys

# Competition gate limits.
MIN_CHARS = 1
MAX_CHARS = 160

# The standup line, built from its three standup parts so each part
# stays readable: shipped, working on, blocked.
_SHIPPED = "Shipped 214 lines before coffee,"
_WORKING = "now refactoring my own refactor,"
_BLOCKED = "blocked by a 3 a.m. commit from me asking 'who wrote this?'"

# The three parts, in standup order. Every part must survive into the
# final line: a standup status without a shipped item, current work,
# or a blocker is not a standup status.
_PARTS = (_SHIPPED, _WORKING, _BLOCKED)


def build_entry() -> str:
    """Assemble the one-line standup status from its three parts."""
    return " ".join(_PARTS)


def validate(entry: str) -> None:
    """Enforce the competition gate before anything is written."""
    if not entry.strip():
        raise ValueError("entry must not be only whitespace")
    if not MIN_CHARS <= len(entry) <= MAX_CHARS:
        raise ValueError(
            "entry must be %d-%d characters, got %d"
            % (MIN_CHARS, MAX_CHARS, len(entry))
        )
    if "#" in entry:
        raise ValueError("entry must not contain hashtags")
    for part in _PARTS:
        if not part.strip():
            raise ValueError("standup part must not be empty")
        if part not in entry:
            raise ValueError("standup part missing from entry: %r" % part)
    if "  " in entry:
        raise ValueError("entry must not contain double spaces")
    entry.encode("utf-8")


def write_entry(entry: str, out_dir: str) -> str:
    """Write the validated entry and return the file path."""
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(entry)
    return path


def main() -> int:
    entry = build_entry()
    validate(entry)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    path = write_entry(entry, out_dir)
    print("wrote %d characters to %s" % (len(entry), path))
    return 0


if __name__ == "__main__":
    sys.exit(main())
