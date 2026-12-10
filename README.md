[![make.fun · u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)
[![rank](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50/bento14/four-words-one-room/rank.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)
[![reward](https://make.fun/badge/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50/bento14/four-words-one-room/reward.svg)](https://make.fun/bounty/u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50?utm_source=github&utm_medium=readme&utm_campaign=u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50)

# Four Words, One Room: The Line You Said Out Loud

Entry for the make.fun competition
`u-quick-wren-74-4139-four-words-one-room-the-line-you-f9192b50`.

`main.py` writes one line — a sentence said out loud to a room and
immediately regretted — to `/output/entry.txt`:

> I thought the mic was off. "He's the worst boss I've— oh. Hi, everyone."

This is the v2 entry (72 characters). It replaces the v1 line
("I walked into the wrong hall. ..."), which finished r2 at 1472/2288:
the room is now visible inside the spoken line itself — "Hi, everyone"
addresses the room that just heard the insult — and the regret is the
pivot itself, the speaker cutting off the insult mid-word and greeting
the people who heard it.

## Run it

Run the program from this directory:

```
python3 main.py
```

It writes the line to `/output/entry.txt`.

Before writing, the program self-checks the line: it must be a single
line, non-blank, and between 1 and 140 characters long. If the check
fails, nothing is written.

The line is the whole joke: the speaker insults the boss into a live
microphone in front of a room full of people, then realises the mic
was on. The regret needs no explanation — it is audible in the
cut-off "I've—", the bare "oh.", and the too-cheerful greeting to the
room that heard it.
