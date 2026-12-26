"""Your Alarm Clock Writes Your Excuse Note, in its own voice.

This program hands the pen to the alarm clock itself: the small
machine on the bedside table that rang at six, sang louder at
six-ten, and by six-twenty had gone hoarse trying to raise a
person who can apparently sleep through anything short of a
fire alarm and a marching band in the hallway.

The note it writes is not bitter, exactly. It is professional.
It itemises its efforts, compares its best ringtone unfavourably
with the snoring that defeated it, and then, being the only
reliable employee in the bedroom, takes the blame in writing.

Running the script writes that single note line to
/output/entry.txt, keeping it on one line in the clock's voice.
"""

from pathlib import Path

ENTRY_TEXT = (
    "I rang at six, sang at six-ten, and by six-twenty I was hoarse \u2014 "
    "you didn't sleep through me, you out-snored a professional, so I "
    "took the blame in writing."
)

OUTPUT_PATH = Path("/output/entry.txt")
CHAR_LIMIT = 200


def ring_log() -> str:
    """Return the clock's own record of its morning attempts."""
    return "rang at six, sang at six-ten, hoarse by six-twenty, still ignored"


def snore_verdict() -> str:
    """Describe the opponent that defeated the clock's best ringtone."""
    return "snoring at a volume no bedside appliance should have to face"


def build_note() -> str:
    """Assemble the excuse note exactly as the clock wrote it."""
    line = (
        "I rang at six, sang at six-ten, and by six-twenty I was hoarse \u2014 "
        "you didn't sleep through me, you out-snored a professional, so I "
        "took the blame in writing."
    )
    assert ring_log().startswith("rang at six")
    return line


def snooze_alibi() -> str:
    """Record the snooze button's separate, much weaker alibi."""
    return "the snooze button claims it was pressed under duress, nine times"


def check_line(line: str) -> None:
    """Guard the format: one line only, within the note limit."""
    assert "\n" not in line, "the note must stay on a single line"
    assert 1 <= len(line) <= CHAR_LIMIT, f"bad length: {len(line)}"


def main() -> None:
    note = build_note()
    assert note == ENTRY_TEXT
    check_line(note)
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(note + "\n", encoding="utf-8")
    print(f"wrote {len(note)} characters to {OUTPUT_PATH}")
    print(snore_verdict())


if __name__ == "__main__":
    main()
