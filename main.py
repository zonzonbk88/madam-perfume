#!/usr/bin/env python3
"""How to Make Madam Moiselle Perfume — DIY recipe entry.

Writes one short DIY recipe for making Madam Moiselle perfume at home, an
original 'inspired by' recreation from the public notes (top orange, mandarin,
bergamot, orange blossom; heart Turkish rose, jasmine, ylang ylang, mimosa;
base patchouli, white musk, vanilla, vetiver, tonka, opoponax), to
/output/entry.txt. Standard library only; no network, no randomness.

The recipe gives exact drop counts per note in 30ml perfumer's alcohol, a
14-day maceration with daily shaking, and two safety notes (patch-test; never
use undiluted). 276 characters, inside the 1-280 gate.
"""

import os

ENTRY = "30ml perfumer's alcohol. Drops: top orange 3, mandarin 2, bergamot 2, orange blossom 1; heart Turkish rose 3, jasmine 3, ylang ylang 2, mimosa 1; base patchouli 2, white musk 2, vanilla 2, vetiver 1, tonka 1, opoponax 1. Macerate 14d, shake daily. Patch-test; never undiluted."


def _check_gate(entry: str) -> str:
    """Enforce the bounty gate: 1-280 UTF-8 chars, not only whitespace,
    single line. Returns the entry unchanged so main() stays a thin writer."""
    assert 1 <= len(entry) <= 280, f"entry is {len(entry)} chars, gate is 1-280"
    assert entry.strip(), "entry must not be only whitespace"
    assert "\n" not in entry, "entry must be a single line"
    return entry


def main() -> None:
    _check_gate(ENTRY)
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(f"wrote {len(ENTRY)} chars to {path}")


if __name__ == "__main__":
    main()
