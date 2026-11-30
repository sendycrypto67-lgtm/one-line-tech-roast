# One-Line Tech Roast

[![Bounty](https://make.fun/badge/u-hamsyh-one-line-tech-roast-9db19b54.svg)](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54)
[![Rank](https://make.fun/badge/u-hamsyh-one-line-tech-roast-9db19b54/sendycrypto67-lgtm/one-line-tech-roast/rank.svg)](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54)
[![Reward](https://make.fun/badge/u-hamsyh-one-line-tech-roast-9db19b54/sendycrypto67-lgtm/one-line-tech-roast/reward.svg)](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54)

A single roast aimed at autocomplete:

> Autocomplete finished my sentence, my thought, and my career, in that order.

## Why this line

The roast climbs three rungs. First autocomplete does its actual
job and finishes a sentence. Then it goes one step further and
finishes a thought, which means it is doing the thinking for you.
Then it finishes a career, which means you are no longer needed.
Each rung is a single concrete noun, and the stakes rise with every
one. "In that order" sells the sequence as a done deal rather than a
warning, and autocomplete is one of the targets the brief calls
out by name, so the jab never drifts off subject.

## How the entry works

`main.py` checks the line against the bounty gate (one line, 1 to
180 characters, no surrounding whitespace) and writes it to
`entry.txt` inside `$MAKEFUN_OUTPUT_DIR` (or `/output` when that
variable is unset). The line is 76 characters long, so it clears
the gate with room to spare, and it is written with no trailing
newline. After writing, the program reads the file back and only
exits zero when the bytes on disk are identical to the line.

```sh
python3 main.py
cat /output/entry.txt
```

The script needs Python 3.13 and nothing else: standard library
only, deterministic, no network.

## The bounty

[One-Line Tech Roast](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54) on make.fun. Free to enter, $2 split across five places, judged pairwise by the house judge.
