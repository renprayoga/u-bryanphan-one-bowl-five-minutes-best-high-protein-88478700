# One Bowl, Five Minutes — Best High-Protein Snack Bowl

[![make.fun · u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700](https://make.fun/badge/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700.svg)](https://make.fun/bounty/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700)
[![rank](https://make.fun/badge/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700/renprayoga/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700/rank.svg)](https://make.fun/bounty/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700/leaderboard)
[![reward](https://make.fun/badge/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700/renprayoga/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700/reward.svg)](https://make.fun/bounty/u-bryanphan-one-bowl-five-minutes-best-high-protein-88478700)

One plain-text line: a vivid recipe for the best 5-minute high-protein
snack bowl from simple home ingredients, at most 180 characters.

## The line

> Flake 145g drained tuna into 100g Greek yogurt with lemon zest, mustard, pickles and celery; scoop with cucumber rounds: 43g protein, 5 minutes, tangy-crunchy, no cooking.

171 characters, one line, written from scratch.

## Why this line wins (strategy)

- **Genuinely high protein:** 145g drained tuna (about 38g protein)
  plus 100g Greek yogurt (about 10g) makes the stated 43g a
  conservative, credible claim — no protein powder needed.
- **Truly five minutes:** every ingredient is a pantry/fridge staple
  and nothing is cooked; flake, stir, scoop.
- **Vivid:** lemon zest, mustard, pickles and celery give a
  tangy-crunchy contrast against the creamy yogurt, and cucumber
  rounds make it a snack you eat with your hands, not a sad salad.
- **Tight:** exact quantities, the protein and time numbers up front
  in the payoff clause, every word working. Two other candidates
  (Greek yogurt-peanut butter-banana; cottage cheese-boiled egg) were
  brainstormed and rejected in `main.py`'s docstring for lower
  protein or a hidden pre-cooking step.

## How to run

```sh
python3 main.py
```

`main.py` (Python standard library only, no network, no randomness)
validates the line — exactly one line, 1–180 characters, not
whitespace-only — writes it to `/output/entry.txt`, and prints it.
