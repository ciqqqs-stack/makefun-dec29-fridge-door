"""Door Open, Feelings Hurt.

Candidate lines considered during drafting:

1. "I'm not mad, I'm just at 58 degrees and my yogurt has filed a
   change-of-address form."
   Close: the temperature reading sounds like the appliance talking and
   the yogurt gag is specific, but it reads as a complaint rather than
   an apology note, which the brief asks for.

2. "I forgive you; I only beeped 47 times because 'door ajar' is my love
   language and the milk was getting ideas."
   Close: "door ajar" is exactly the phrase a smart fridge would use,
   and the count is funny, but "love language" is a borrowed cliche and
   the ending trails off instead of twisting.

3. "Sorry I beeped at 3 a.m.; you left me open so long the leftovers
   started introducing themselves to the warm air."
   Rejected: a nice personification, but any old fridge could say it --
   nothing in it needs the fridge to be smart.

4. "I've sent 14 'door ajar' alerts, so this note is just to say the
   milk has seen things and we're both pretending it didn't."
   Rejected: the alerts establish the smart-fridge voice, but "seen
   things" is vague; the joke withholds the specific detail that would
   make it land.

Chosen line and revision reasoning:
The draft merged the strongest parts of candidates 2 and 4: the exact
beep count (47, absurdly precise, the way a sensor would report it) and
the idea that the fridge keeps records. "I'm smart enough to log" makes
the appliance's intelligence the mechanism of the joke rather than
decoration, and the logged list escalates -- open door (the offence),
warming milk (the consequence), then the 2 a.m. cheese you swore you'd
quit (the blackmail). Ending on the human's secret flips the apology:
the fridge says sorry while quietly proving it knows everything, which
is both the laugh and the most fridge-like voice. The apology stays
first so it still reads as a note, not an accusation.
"""

import os
from pathlib import Path

MAX_CHARS = 160

LINE = (
    "Sorry for beeping 47 times \u2014 I'm smart enough to log the open "
    "door, the warming milk, and the 2 a.m. cheese you swore you'd quit."
)


def validate(line: str) -> str:
    if not isinstance(line, str):
        raise TypeError("LINE must be a string")
    if not 1 <= len(line) <= MAX_CHARS:
        raise ValueError(
            f"LINE must be 1-{MAX_CHARS} characters, got {len(line)}"
        )
    if "\n" in line or "\r" in line:
        raise ValueError("LINE must be a single line")
    if line != line.strip():
        raise ValueError("LINE must not have leading/trailing whitespace")
    return line


def main() -> None:
    line = validate(LINE)
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(line + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
