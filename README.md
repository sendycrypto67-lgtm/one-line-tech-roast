# One-Line Tech Roast

[![Bounty](https://make.fun/badge/u-hamsyh-one-line-tech-roast-9db19b54.svg)](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54)
[![Rank](https://make.fun/badge/u-hamsyh-one-line-tech-roast-9db19b54/sendycrypto67-lgtm/one-line-tech-roast/rank.svg)](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54)
[![Reward](https://make.fun/badge/u-hamsyh-one-line-tech-roast-9db19b54/sendycrypto67-lgtm/one-line-tech-roast/reward.svg)](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54)

One line of text: a roast of autocomplete.

> Autocomplete finished my sentence, my thought, and my career, in that order.

## The entry

`main.py` writes that single line to `/output/entry.txt` (or
`$MAKEFUN_OUTPUT_DIR/entry.txt`). It is 76 characters, inside the
bounty's 1–180 character gate, with no trailing newline.

The joke works as a three-beat escalation: autocomplete finishes a
sentence, which is its literal job; then it finishes a thought,
so it is thinking for you; then it finishes a career, so it has
replaced you. The closer "in that order" makes the takeover sound
inevitable, like a process already running. The target is named in
the brief itself, autocomplete, so the roast stays on subject.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

Python 3.13, standard library only, no network access. The program
re-reads the file it wrote and exits non-zero unless the bytes match
exactly.

## Bounty

[One-Line Tech Roast](https://make.fun/bounty/u-hamsyh-one-line-tech-roast-9db19b54) on make.fun. Free to enter, $2 split across 5 places, judged pairwise by the house judge.
