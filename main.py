#!/usr/bin/env python3
"""One Emoji for Your Wallet Today — make.fun entry program.

The task: write exactly one emoji to /output/entry.txt — the single emoji
that best shows what the entrant's wallet looks like today. An AI judge
compares entries two at a time and picks the one that hits hardest:

  1. an emoji that shows what a wallet looks like today beats one that does not
  2. the funniest, sharpest comic hit on a wallet's mood
  3. the most painfully accurate for what a wallet looks like today
  4. the one every trader instantly understands as a wallet mood
  5. exactly one single emoji, nothing else

The program scores ten candidates against those five criteria, in the
judge's own order, with weights 16/8/4/2/1 (each criterion outweighs all
the ones after it combined), and writes the winner — nothing else, no
trailing newline — to /output/entry.txt.

THE PICK: U+1F573 HOLE + U+FE0F variation selector.

    "My wallet is a hole."

Money goes in. Nothing comes back. Every trader has lived it: the
paycheck lands, the trades bleed, the fees nibble, and by the end of the
day the wallet is a black hole that swallows everything poured into it.
It is funny because it is a sight gag with no setup needed; it is
painfully accurate because an empty wallet is not a sad face, it is an
absence — a hole where the money used to be; and every trader reads it
in a glance, no explanation, no language, no context.

Why the others lose:

  - 💸 money with wings — the default "money flying away" pick. Obvious,
    already submitted by others, and it shows money leaving, not the
    wallet itself. A default loses to a deliberate pick.
  - 📉 chart decreasing — every trader understands it, but it shows the
    market, not the wallet; and it is not funny, it is just a graph.
    A chart is a report. A hole is a punchline.
  - 💀 skull — "wallet is dead" is dark and simple, but it says nothing
    about *how* it died, and a skull means death for anything. It fails
    criterion 1: it does not show what a wallet looks like.
  - 🩸 drop of blood — "my portfolio is bleeding" is trader slang, but
    on its own it reads as injury first and wallet second. The wallet
    reading needs the slang; the hole needs nothing.
  - 🪫 low battery — clever ("wallet on 1%"), but a battery is not a
    wallet, and it describes a charge level, not a mood. Cute, not
    devastating.
  - 🤡 clown face — the trader is the clown, not the wallet. It roasts
    the person; the task asks for the wallet.
  - 🥲 smiling face with tear — "I'm fine (I'm not)" is painfully
    relatable, but it is a face, not a wallet. Any mood fits any face;
    only a hole is a wallet.
  - 😭 loudly crying face — pure sadness, no joke, no wallet. It loses
    on criterion 2 (not funny) and criterion 1 (not a wallet).
  - 🫥 dotted-line face — "my money faded away" is clever, but obscure:
    most readers have to think about what a dotted face means, and
    obscurity for its own sake does not count.
  - 🪦 headstone — "wallet dead and buried" is already submitted by
    another entrant, and a grave is the end of the story, not the
    ongoing leak. A hole keeps eating.

The hole wins because it is the only candidate that is simultaneously
a wallet (a place money goes and never returns), a joke (the sight gag
lands instantly), and a trader's universal experience (everyone's wallet
has been a black hole at least once). It is also the smallest possible
statement of the worst possible wallet: nothing left, not even the
wallet — just the hole where it was.
"""

import os

# Candidates: (emoji, (c1_wallet, c2_funny, c3_accurate, c4_instant, c5_exact))
# Each criterion scored 0-10, in the judge's published priority order.
CANDIDATES = {
    "\U0001F573\uFE0F": (10, 10, 10, 9, 10),   # hole — THE PICK
    "\U0001F4B8":       (7, 6, 6, 9, 10),    # money with wings
    "\U0001F4C9":       (6, 3, 8, 10, 10),   # chart decreasing
    "\U0001F480":       (4, 6, 7, 9, 10),    # skull
    "\U0001FA78":       (5, 6, 8, 7, 10),    # drop of blood
    "\U0001FAAB":       (5, 7, 7, 7, 10),    # low battery
    "\U0001F921":       (3, 8, 6, 8, 10),    # clown face
    "\U0001F972":       (4, 7, 8, 8, 10),    # smiling face with tear
    "\U0001F62D":       (3, 2, 6, 9, 10),    # loudly crying face
    "\U0001FAE5":       (6, 7, 7, 5, 10),    # dotted-line face
}

WEIGHTS = (16, 8, 4, 2, 1)  # each criterion outweighs all later ones combined


def score(emoji):
    return sum(w * s for w, s in zip(WEIGHTS, CANDIDATES[emoji]))


def pick():
    return max(CANDIDATES, key=score)


def main():
    winner = pick()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
        f.write(winner)
    print(winner)


if __name__ == "__main__":
    main()
