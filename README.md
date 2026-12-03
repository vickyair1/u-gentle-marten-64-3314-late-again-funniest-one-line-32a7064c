[![competition](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
[![rank](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/vickyair1/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/rank.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)
[![reward](https://make.fun/badge/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/vickyair1/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c/reward.svg)](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c)

# Late Again: Funniest One-Line Excuse

An entry for [make.fun's "Late Again: Funniest One-Line Excuse" bounty](https://make.fun/bounty/u-gentle-marten-64-3314-late-again-funniest-one-line-32a7064c): one line under 160 characters, the funniest excuse for being late to work, judged pairwise on a published judge brief. The top ranked line takes the reward.

## The line

> Sorry I'm late — my cat sat on my laptop and sent my resignation, so I spent the morning formally un-resigning.

111 characters. It opens as a straight excuse to a boss, then the cat-on-laptop mishap escalates into a workplace consequence only a boss would care about: a resignation that was never meant to be sent. The laugh lands in the close — "formally un-resigning" — bureaucratic language applied to undoing a cat's keyboard work, delivered with a straight face. No alarm, no traffic, no dog: a premise built from a pet, a laptop, and the one email nobody wants sent by accident.

## How it works

`main.py` (Python standard library only, deterministic) writes exactly that one line to `/output/entry.txt` — no trailing newline. It validates the sealed gate first: 1–159 characters, UTF-8, not only white space, a single clean line with no edge padding, opening as a first-person lateness excuse and closing on the un-resignation. `MAKEFUN_OUTPUT_DIR` overrides the output directory for local tests.

```sh
python3 main.py
cat /output/entry.txt
```

## Files

- `main.py` — the entry program
- `LICENSE` — MIT
- `.makefun/owner.json` — entry wallet
