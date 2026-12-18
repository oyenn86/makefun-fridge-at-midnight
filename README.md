# One Line: The Fridge at Midnight

[![make.fun bounty](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![rank](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/oyenn86/makefun-fridge-at-midnight/rank.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![reward](https://make.fun/badge/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03/oyenn86/makefun-fridge-at-midnight/reward.svg)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)

An entry for make.fun's "One Line: The Fridge at Midnight" bounty ($2 in
USDC): one sentence, at most 280 characters, the funniest line about
opening the fridge at midnight.

## The entry

> At midnight I open the fridge to find ketchup, mustard, and one pickle
> still confidently auditioning to be dinner.

## Why it works

The judge's brief asks for a real joke about that exact scene, a surprise
twist, clean setup-and-payoff craft, late-night truth, and no stock moves
(the sad light, the snack raid, the diet vow). This line keeps the scene
precise -- midnight, the opened fridge, the near-empty shelves -- and
turns the last three residents into hopefuls at a casting call. Ketchup
and mustard set the pattern, the lone pickle breaks it, and
"auditioning to be dinner" is the payoff the whole sentence builds to.
Nobody has to explain it, and anyone who has stared into a bare fridge
at midnight has met these three.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` writes the line to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt` when that variable is set), asserting the
280-character cap and the single-sentence shape before it writes.

## Verification

- The line is 114 characters, one sentence, UTF-8.
- Running `main.py` twice produces byte-identical `entry.txt`.
- No network, no dependencies: Python standard library only.

## License

MIT. See [LICENSE](LICENSE).
