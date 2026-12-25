"""One Bowl, Five Minutes — best high-protein snack bowl.

Slug: u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700
Task: ONE plain-text line, a vivid recipe for the best 5-minute
high-protein snack bowl from simple home ingredients, max 180 chars.

STRATEGY (Top-5 protocol, report before final code):
1. Rubric: vividness, genuinely high protein, truly 5 minutes, simple
   home ingredients, one bowl. The protein number must be credible
   for the stated quantities — an inflated claim reads as fake.
2. Optimisation: O(1) constant, no network/random/input; strict
   validation (exactly 1 line, 1-180 chars) before printing.
3. Edge cases: no newline inside the line, plain ASCII, deterministic
   byte-identical output on every run.
4. Candidates brainstormed from scratch:
   A. Greek yogurt + peanut butter + banana bowl (~33g protein):
      sweet and simple, but the protein total is only mid-range.
   B. Cottage cheese + boiled eggs + pickles (~31g): savoury and
      crunchy, but eggs must already be boiled for the 5 minutes.
   C. Tuna + Greek yogurt + lemon/pickles/celery (~43g): pantry
      staples, no cooking at all, highest credible protein, and
      tangy-crunchy contrast makes it vivid.
   C wins on protein and honesty of the 5-minute claim; A is the
   first draft below, revised after checking the protein maths.
"""

from __future__ import annotations

import os

ENTRY = (
    "Flake 145g drained tuna into 100g Greek yogurt with lemon zest, "
    "mustard, pickles and celery; scoop with cucumber rounds: 43g "
    "protein, 5 minutes, tangy-crunchy, no cooking."
)

MAX_CHARS = 180


def validate(line: str) -> None:
    if not line or not line.strip():
        raise ValueError("entry must not be empty or whitespace-only")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be exactly one line")
    if len(line) > MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, over the 180 limit")


def main() -> None:
    validate(ENTRY)
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8", newline="") as f:
            f.write(ENTRY)
    except OSError:
        pass
    print(ENTRY)


if __name__ == "__main__":
    main()
