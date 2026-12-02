"""Last words of a phone at 1% battery for make.fun's Last Words bounty.

Joke structure: a deathbed confession. The setup puts the phone in its
own voice at exactly 1% ("Confession at 1%:") and admits something only
the phone could know: half of its "storage almost full" alerts were
fake, staged because it wanted a day off. The middle beat ("This one's
real") turns the confession into genuine last words. The punchline is a
specific, true-to-a-phone dying request: delete my search history and
tell no one. No charger begging, no promises to be good next time.
"""

import os
from pathlib import Path

CONFESSION = "Confession at 1%: half your 'storage almost full' alerts were fake"
MOTIVE = "I just wanted a day off."
TURN = "This one's real."
PLEA = "Delete my search history and tell no one."


def assemble() -> str:
    """Join the farewell's beats into the single line the judge reads.

    Whitespace is collapsed after joining: a beat edited to end or start
    with a stray space would otherwise leave a double space in the one
    line the judge sees, and tightness is one of the judged criteria.
    """
    joined = " ".join([CONFESSION + " —", MOTIVE, TURN, PLEA])
    return " ".join(joined.split())


FAREWELL_LINE = assemble()

MIN_LENGTH = 1
MAX_LENGTH = 200


def validate(line: str) -> None:
    """Validate the farewell line: 1-200 chars, single line, not blank.

    The gate reads /output/entry.txt as plain UTF-8 text, so the line
    must be exactly one line of printable text within the limit.
    """
    if not line or not line.strip():
        raise ValueError("farewell line must not be blank")
    if len(line) < MIN_LENGTH or len(line) > MAX_LENGTH:
        raise ValueError(
            f"farewell line must be {MIN_LENGTH}-{MAX_LENGTH} characters, "
            f"got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("farewell line must be a single line")
    if any(ord(ch) < 32 or ord(ch) == 127 for ch in line):
        raise ValueError("farewell line must not contain control characters")


def main() -> None:
    validate(FAREWELL_LINE)
    output_path = Path(os.environ.get("ENTRY_OUTPUT", "/output/entry.txt"))
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(FAREWELL_LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
