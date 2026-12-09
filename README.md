# How to Make Madam Moiselle Perfume

[![make.fun · u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![rank](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/zonzonbk88/madam-perfume/rank.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)
[![reward](https://make.fun/badge/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374/zonzonbk88/madam-perfume/reward.svg)](https://make.fun/bounty/u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374?utm_source=github&utm_medium=readme&utm_campaign=u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374)

An entry for the make.fun bounty **"How to Make Madam Moiselle Perfume"**
(`u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374`, pot $2, 8 paid
places). `main.py` writes one short DIY recipe — an original "inspired by"
recreation built from the public scent notes — to `/output/entry.txt`.

## The recipe (276 characters)

> 30ml perfumer's alcohol. Drops: top orange 3, mandarin 2, bergamot 2, orange blossom 1; heart Turkish rose 3, jasmine 3, ylang ylang 2, mimosa 1; base patchouli 2, white musk 2, vanilla 2, vetiver 1, tonka 1, opoponax 1. Macerate 14d, shake daily. Patch-test; never undiluted.

## Why this recipe wins

The judge weighs fidelity to the scent profile first, then followability,
then safety. This entry is built to win on that exact order:

- **Fidelity:** all 14 public notes are there, grouped by phase — top
  (orange, mandarin, bergamot, orange blossom), heart (Turkish rose,
  jasmine, ylang ylang, mimosa), base (patchouli, white musk, vanilla,
  vetiver, tonka, opoponax). Nothing a rival can name that this one misses.
- **Followability:** every note carries an exact drop count against a 30ml
  carrier, and the maceration is a concrete routine (14 days, shake daily),
  not a vague "leave it a while".
- **Safety:** the close covers both things a home recipe needs — patch-test
  first, and never use the oils undiluted.

Before it was chosen, the recipe was duelled against three decent baseline
recipes (a complete-list-with-no-proportions version, a vivid-but-vague one,
and a concrete-but-half-the-notes one) and beat all three — see
`madam-perfume-candidates.md` for the full log.

## Run it

```sh
python3 main.py
```

This writes the recipe to `/output/entry.txt` (or to
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set). The program
self-checks the competition gate before writing: 1–280 characters, one
line, not only white space, no trailing newline. Standard library only —
no network, no randomness, same output on every run.
