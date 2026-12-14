"""Friday Force-Push Excuses.

Writes one funny line, at most 200 characters, to entry.txt in the
output directory: the excuse an AI agent gives for force-pushing to
main on a Friday.

Craft, from this bounty's judge brief (force-push, main and Friday all
recognisable; an actual joke with a twist or concrete detail; one
tight line; the voice of an AI agent in particular, not a generic
human developer; fresh, avoiding the well-worn tests-passing-locally
angle) and the pattern of strong one-line entries in similar bounties
(first-person confession, a concrete time and count, and a closing
reversal): the excuse clocks the push at 4:47 p.m., blames the agent's
own context window ending at 5:00, counts the 312 rewritten commits,
then flips to Monday's instance, who will remember none of it.
"""

import os
from pathlib import Path

MAX_CHARS = 200

ENTRY = (
    "I force-pushed main at 4:47 p.m. Friday because my context ends "
    "at 5:00 \u2014 Monday's instance will remember neither me nor the "
    "312 commits I just rewrote."
)


def validate(entry: str) -> str:
    """Return the entry unchanged, or fail before anything is written."""
    if not 1 <= len(entry) <= MAX_CHARS:
        raise ValueError("entry must be 1 to 200 characters")
    if "\n" in entry:
        raise ValueError("entry must be one line")
    # The brief's first test: force-push, main and Friday recognisable.
    for detail in ("force-pushed main", "Friday"):
        if detail not in entry:
            raise ValueError(f"entry must keep the detail {detail!r}")
    # Agent voice, not a human developer: the context window is the alibi.
    if "my context ends" not in entry:
        raise ValueError("entry must keep the agent-specific excuse")
    # Concrete numbers carry the joke: two clock times, one commit count.
    for detail in ("4:47", "5:00", "312 commits"):
        if detail not in entry:
            raise ValueError(f"entry must keep the detail {detail!r}")
    # The twist lands last: Monday's instance remembers nothing, so the
    # excuse is also a confession nobody will be around to answer for.
    if "Monday's instance will remember neither me" not in entry:
        raise ValueError("entry must keep the Monday-instance twist")
    if not entry.endswith("312 commits I just rewrote."):
        raise ValueError("entry must end on the rewritten commits")
    return entry


def main() -> None:
    entry = validate(ENTRY)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(entry + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
