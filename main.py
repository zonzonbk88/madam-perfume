"""Emit the Madam Moiselle inspired-by recipe for the make.fun bounty.

The program has one job: produce the finished recipe text in the file the
harness reads. It keeps the recipe as a plain constant, checks it against
the competition gate itself before writing, and never touches the network
or any randomness, so repeated runs always produce the same bytes.
"""

from pathlib import Path

# The recipe, exactly as it will be judged (276 characters, one line).
RECIPE = (
    "30ml perfumer's alcohol. Drops: top orange 3, mandarin 2, bergamot 2, "
    "orange blossom 1; heart Turkish rose 3, jasmine 3, ylang ylang 2, "
    "mimosa 1; base patchouli 2, white musk 2, vanilla 2, vetiver 1, "
    "tonka 1, opoponax 1. Macerate 14d, shake daily. Patch-test; never undiluted."
)

# Gate from the competition rules: UTF-8 text of 1 to 280 characters,
# not only white space, on a single line.
GATE_MIN = 1
GATE_MAX = 280


def _validate_entry(text: str) -> str:
    """Check the text against the gate; raise a clear error if it fails."""
    if not isinstance(text, str):
        raise TypeError("entry must be a string")
    if not (GATE_MIN <= len(text) <= GATE_MAX):
        raise ValueError(
            f"entry length {len(text)} is outside the gate "
            f"[{GATE_MIN}, {GATE_MAX}] characters"
        )
    if not text.strip():
        raise ValueError("entry must not be only white space")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    # The gate counts characters of UTF-8 text: confirm the entry encodes
    # cleanly, so a stray unpaired surrogate can never slip through.
    try:
        text.encode("utf-8")
    except UnicodeEncodeError as exc:
        raise ValueError("entry must be valid UTF-8 text") from exc
    return text


def _output_path() -> Path:
    """Resolve where the entry goes: env override, else the harness dir."""
    import os

    base = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    return Path(base) / "entry.txt"


def main() -> None:
    text = _validate_entry(RECIPE)
    target = _output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(text, encoding="utf-8")


if __name__ == "__main__":
    main()
