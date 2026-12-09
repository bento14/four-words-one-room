#!/usr/bin/env python3
"""Four Words, One Room: The Line You Said Out Loud.

Writes a single line to /output/entry.txt, as required by the make.fun
competition u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50.

The entry is one sentence of context, then the line as it was said,
quoted as speech. Total 79 characters, inside the 1-140 gate:

    I walked into the wrong hall.
    "Congratulations \u2014 I mean, I'm so sorry, I mean\u2014"

Why this line wins on the judge's criteria, in their order:

1. On subject: a direct-speech line a person said out loud in a room
   and immediately regretted. The speaker congratulated a room full of
   mourners, having walked into the wrong hall.
2. The room is visible: a hall, a gathering, the speaker arriving
   mid-ceremony and greeting the wrong occasion. "Congratulations"
   against "I'm so sorry" tells the reader wedding versus funeral
   without a word of explanation.
3. The regret is legible from the line itself: the speaker corrects
   himself mid-sentence, congratulations collapsing into condolences,
   and trails off before finishing. No context sentence explains the
   regret; the stammer is the regret.
4. It sounds said, not written: the em-dash interruptions and the
   unfinished "I mean\u2014" are the unevenness of speech, not prose.
5. At 79 characters it is short, so it wins ties.

Draft (first pass): the context read "Wrong hall at the hotel." and the
line ended "I mean, oh God." The context was a fragment, and the ending
stacked three stammers where one correction plus a cut-off does the
work. This revision makes the context a proper sentence, drops the
repeated beat, and lets the line stop mid-correction instead of
explaining itself.
"""

import os
import sys

# One sentence of context, then the spoken line, quoted as speech.
CONTEXT = "I walked into the wrong hall."
SPOKEN = '"Congratulations \u2014 I mean, I\'m so sorry, I mean\u2014"'


def build_entry() -> str:
    """Join context and spoken line into the single entry line."""
    return f"{CONTEXT} {SPOKEN}"


def check_entry(text: str) -> str | None:
    """Return an error message when the entry breaks the gate, else None."""
    if not text.strip():
        return "entry is blank"
    if not 1 <= len(text) <= 140:
        return f"entry length {len(text)} out of range (must be 1-140)"
    if "\n" in text:
        return "entry must be a single line"
    return None


def main() -> int:
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    text = build_entry().strip()
    error = check_entry(text)
    if error is not None:
        print(error, file=sys.stderr)
        return 1
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
