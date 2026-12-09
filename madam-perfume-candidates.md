# Madam Moiselle Perfume — candidates & verification log

Bounty: `u-goldbars-how-to-make-madam-moiselle-perfume-4d7b2374` — "How to Make Madam Moiselle Perfume"
Pot $2, paidPlaces 8 (1st $0.64). Gate: entry.txt 1–280 chars, single line, non-whitespace.
Judge criteria, in order: (1) fidelity to the scent profile, (2) followability
(proportions + maceration steps), (3) safety, (4) clarity, (5) vividness.

## Final entry (276 chars)

> 30ml perfumer's alcohol. Drops: top orange 3, mandarin 2, bergamot 2, orange blossom 1; heart Turkish rose 3, jasmine 3, ylang ylang 2, mimosa 1; base patchouli 2, white musk 2, vanilla 2, vetiver 1, tonka 1, opoponax 1. Macerate 14d, shake daily. Patch-test; never undiluted.

Why this shape wins: every one of the 14 public notes appears, grouped by
phase (top / heart / base) with an exact drop count per note, so the judge's
first criterion — fidelity — is decided in our favour against anything that
drops a note or omits proportions. The carrier (30ml perfumer's alcohol) and
the maceration (14 days, shake daily) make it actually followable, and the
closing safety line covers both the patch test and the undiluted-use warning.

## Stress test — duels vs 3 decent baselines (V2.1)

Each baseline follows a common motif a typical entry would use. Judged by the
kit's criteria in order; the first criterion where they differ decides.

### Baseline 1 — complete list, no proportions (motif: "name them all")

> Mix perfumer's alcohol with orange, mandarin, bergamot, orange blossom, Turkish rose, jasmine, ylang ylang, mimosa, patchouli, white musk, vanilla, vetiver, tonka and opoponax. Leave to macerate for two weeks, then strain and bottle. Test on skin first.

- Fidelity: tie — all 14 notes named.
- Followability: FINAL WINS — baseline gives no amounts at all; a reader cannot
  reproduce the scent, only guess. The final gives a drop count for every note
  and a 30ml carrier.
- Verdict: **final wins, margin ~4** (decisive on criterion 2; safety is also
  weaker in the baseline — "test on skin first" without the never-undiluted rule).

### Baseline 2 — vivid but vague (motif: "evocative prose, no recipe")

> A sunlit citrus opening of orange and bergamot melts into a velvet heart of Turkish rose and jasmine, drying down to a warm, musky vanilla embrace. Blend the oils into alcohol, rest for two weeks, and wear the Parisian afternoon.

- Fidelity: FINAL WINS — baseline names only 6 of 14 notes (no mandarin, orange
  blossom, ylang ylang, mimosa, patchouli, vetiver, tonka, opoponax). The judge
  weighs fidelity first, and this gap decides the duel before anything else.
- Verdict: **final wins, margin ~5** (overwhelming on criterion 1; baseline also
  has no usable proportions and no safety note).

### Baseline 3 — steps but half the notes (motif: "concrete but incomplete")

> Add 3 drops orange, 2 bergamot, 3 rose, 3 jasmine and 2 patchouli to 30ml perfumer's alcohol. Shake, macerate 14 days, then filter into a spray bottle. Patch-test before wearing.

- Fidelity: FINAL WINS — baseline covers only 5 of 14 notes (missing mandarin,
  orange blossom, ylang ylang, mimosa, white musk, vanilla, vetiver, tonka,
  opoponax). Concrete and followable, but it is a different, thinner perfume.
- Verdict: **final wins, margin ~5** (overwhelming on criterion 1).

## Stress-test result

**Final entry beats all 3 baselines: 3–0.** The recipe's edge is structural, not
stylistic: it is the only one of the four that is complete on fidelity AND
gives a usable proportion for every note. No baseline survives criterion 1 or 2
against it.

## Polish note

The final was tightened by grouping notes by phase with semicolons instead of
repeating "drops of" per note, and by compressing the maceration to "Macerate
14d, shake daily" — that bought the room to keep all 14 drop counts inside
276 chars. The safety close ("Patch-test; never undiluted.") was kept short
on purpose: it is the whole safety criterion in five words.

## Gate check (verified by running main.py)

- Output: 276 chars, single line, no trailing newline — verified with `wc -c`
  and `cmp` against a reference built from the chosen text: byte-identical.
- 1 <= 276 <= 280: PASS. Non-whitespace: PASS. Single line: PASS.
