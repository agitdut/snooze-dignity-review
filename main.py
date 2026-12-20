#!/usr/bin/env python3
"""Snooze Dignity Review.

Writes a single one-line review of one very specific bedside alarm
clock: the red-eyed loan shark that shrieks at 6:30 and then sells
back a little dignity nine snooze-minutes at a time.

The program is standard-library only and fully deterministic. Every
run writes byte-identical output to /output/entry.txt, falling back
to ./entry.txt where /output is not writable. Before writing, the
line is validated against the contest gate (UTF-8 text, 1 to 140
characters, not only white space, exactly one line), so a careless
edit fails loudly instead of shipping an invalid entry.
"""

from pathlib import Path

# The review itself. A compact 4/5 rating first, because it is a
# review (five star glyphs said the same thing in twice the space);
# then one metaphor carried all the way through -- a loan shark --
# pinned to this exact clock by its red glow, its 6:30 shriek and its
# nine-minute snooze, which becomes the punchline: dignity sold back
# in instalments. An earlier draft stacked two extra similes (plotting
# all night, shrieking like it won); cutting them left every word
# doing work toward the same joke.
REVIEW = (
    "4/5: this red-eyed loan shark shrieks at 6:30, "
    "then sells my dignity back 9 snooze-minutes at a time."
)

# Details that pin the review to this one clock rather than clocks in
# general. If a future edit drops one, the line gets vaguer and this
# check fails before anything is written.
REQUIRED_DETAILS = ("red-eyed", "6:30", "snooze")

MAX_CHARS = 140


def validate(line: str) -> str:
    """Return the line unchanged if it passes the entry gate."""
    if not line.strip():
        raise ValueError("review must not be only white space")
    if "\n" in line or "\r" in line:
        raise ValueError("review must be exactly one line")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"review is {len(line)} characters; gate allows 1-{MAX_CHARS}"
        )
    # The gate reads UTF-8 text; make sure the line encodes cleanly.
    line.encode("utf-8")
    missing = [detail for detail in REQUIRED_DETAILS if detail not in line]
    if missing:
        raise ValueError(f"review lost its specific details: {missing}")
    return line


def output_path() -> Path:
    """Prefer /output/entry.txt; fall back to ./entry.txt locally."""
    preferred = Path("/output/entry.txt")
    try:
        preferred.parent.mkdir(parents=True, exist_ok=True)
        probe = preferred.parent / ".write-probe"
        probe.write_bytes(b"")
        probe.unlink()
        return preferred
    except OSError:
        return Path("entry.txt")


def main() -> None:
    line = validate(REVIEW)
    path = output_path()
    # No trailing newline games: the same bytes on every run.
    path.write_text(line, encoding="utf-8")


if __name__ == "__main__":
    main()
