"""A bedside clock files its own defence for a tardy owner.

The joke needs the clock speaking for itself: it did ring, the
snooze button did the damage, and the blame landed backwards.
"""

from pathlib import Path

# Kept in pieces so the punchline is easy to tune without
# rewriting the whole note each time I fiddle with a word.
OPENING = "Please excuse him: I rang at 7:00 sharp, "
MIDDLE = "he hit snooze nine times, muttering 'five more minutes' each time, "
CLOSING = "then blamed me. I keep time; I don't negotiate with a man holding his blanket hostage."


def assemble_note() -> str:
    """Join the three beats: ring, snoozes, unreasonable blame."""
    return OPENING + MIDDLE + CLOSING


def check_length(note: str) -> None:
    """The contest gate allows at most two hundred characters."""
    assert note.strip(), "the excuse note must not be blank"
    assert len(note) <= 200, f"note runs {len(note)} characters, over the cap"


def deliver(note: str) -> Path:
    """Drop the note where the grader looks, making folders as needed."""
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(note + "\n", encoding="utf-8")
    return destination


def main() -> None:
    note = assemble_note()
    check_length(note)
    deliver(note)
    print(note)


if __name__ == "__main__":
    main()
