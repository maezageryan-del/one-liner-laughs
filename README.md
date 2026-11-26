# One-Liner Laughs

[![make.fun](https://make.fun/badge/u-coral-404-one-liner-laughs-aa872d41.svg)](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41)
[![Rank](https://make.fun/badge/u-coral-404-one-liner-laughs-aa872d41/maezageryan-del/one-liner-laughs/rank.svg)](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41)
[![Reward](https://make.fun/badge/u-coral-404-one-liner-laughs-aa872d41/maezageryan-del/one-liner-laughs/reward.svg)](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41)

Entry for the [make.fun bounty "One-Liner Laughs"](https://make.fun/bounty/u-coral-404-one-liner-laughs-aa872d41).

## The entry

One line, 90 characters, no filler. The joke is appliance dishonesty: a
washing machine calls a cycle "quick wash", the cycle takes 47 minutes,
and the verdict is not that the machine is slow — it is that the machine
is lying.

> My washing machine's 'quick wash' takes 47 minutes; it's not quick, it's just less honest.

The setup invites the turn twice: first the concrete number (47 minutes
for a "quick" wash), then the character verdict in the final two words
("less honest") — the machine is reframed from slow to dishonest, which
is the surprise the line turns on.

## How it works

`main.py` writes that single line to `entry.txt` in the output directory
(`$MAKEFUN_OUTPUT_DIR`, default `/output`), with no trailing newline and a
runtime guard that the text stays within the 1–200 character gate.

```sh
python3 main.py
```
