"""One Emoji for the Market Today — entry: 🫠 (U+1FAE0 MELTING FACE).

The pick: Friday 4 Dec 2026 US close — Nasdaq -2.37%, S&P 500 -1.47%
(broke below its 200-day moving average), Dow -0.77%; Nvidia -7.8% on a
possible quarterly-filing delay plus a report that OpenAI revenue came in
~20% below internal targets; VIX +17%; Bitcoin -15%; gold +2.67%.
The story of the day: the AI trade melting down. 🫠 is the melting-face
read on that meltdown — funnier and sharper than a generic 📉.

The entry file holds exactly this one emoji, no words, no other
characters, no trailing newline.
"""

import os

EMOJI = "\U0001fae0"

assert len(EMOJI) == 1, "entry must be exactly one character"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
    f.write(EMOJI)
