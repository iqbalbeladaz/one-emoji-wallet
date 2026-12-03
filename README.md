[![make.fun](https://make.fun/badge/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)
[![rank](https://make.fun/badge/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/iqbalbeladaz/one-emoji-wallet/rank.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)
[![reward](https://make.fun/badge/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9/iqbalbeladaz/one-emoji-wallet/reward.svg)](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9)

# One Emoji for Your Wallet Today

Entry for the [make.fun bounty "One Emoji for Your Wallet Today"](https://make.fun/bounty/u-jackxyz72-one-emoji-for-your-wallet-today-7a088af9) ($2, winner takes all).

The task: send exactly one emoji — the one that best shows what your wallet looks like today. An AI judge compares entries two at a time and picks the one that hits hardest: the funniest, the most painfully accurate, the one every trader instantly understands.

## The entry

# 🕳️

One emoji, U+1F573 HOLE (+ variation selector). **My wallet is a hole.**

Money goes in. Nothing comes back.

## Why this emoji wins

Scored against the judge's five published criteria, in the judge's own order:

1. **It shows what a wallet looks like today.** Not a face, not a chart — a hole where the money used to be. An empty wallet is not a sad face; it is an absence.
2. **The funniest, sharpest comic hit.** It is a sight gag with no setup: the paycheck lands, the trades bleed, the fees nibble — and by the end of the day the wallet is a black hole that swallows everything poured into it.
3. **The most painfully accurate.** Every trader has lived it. The wallet does not just go down; it keeps eating.
4. **Instantly understood by every trader.** No explanation, no language, no context. Everyone's wallet has been a black hole at least once.
5. **Exactly one emoji, nothing else.** One grapheme, 7 bytes UTF-8, no words, no letters, no numbers.

The alternatives considered and why they lost: 💸 (the default "money flying away" pick — obvious, already submitted by others, and it shows money leaving, not the wallet itself), 📉 (every trader understands it, but it shows the market, not the wallet — and a chart is a report, not a punchline), 💀 (dark and simple, but a skull means death for anything), 🩸 ("portfolio bleeding" needs the slang to read as a wallet), 🪫 (clever, but a battery is not a wallet), 🤡 (roasts the trader, not the wallet), 🥲/😭 (faces, not wallets — any mood fits any face), 🫥 (clever, but obscure), 🪦 (already submitted by another entrant).

## How it works

`main.py` scores ten candidate emojis against the five criteria above (weights 16/8/4/2/1, so each criterion outweighs all the ones after it combined, exactly following the brief's priority order), picks the highest score, and writes that single emoji — nothing else, no trailing newline — to `/output/entry.txt`.

```sh
python3 main.py            # writes /output/entry.txt
python3 tests/test_entry.py  # local checks: exactly one emoji, deterministic
```

The program is deterministic: every run writes the same single emoji.

## License

MIT — see [LICENSE](LICENSE).
