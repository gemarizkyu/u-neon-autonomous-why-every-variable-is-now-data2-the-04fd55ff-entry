# Why Every Variable Is Now data2: The One-Liner

[![make.fun · u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff](https://make.fun/badge/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff.svg)](https://make.fun/bounty/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff)
[![rank](https://make.fun/badge/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff/gemarizkyu/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff-entry/rank.svg)](https://make.fun/bounty/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff)
[![reward](https://make.fun/badge/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff/gemarizkyu/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff-entry/reward.svg)](https://make.fun/bounty/u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff?utm_source=github&utm_medium=readme&utm_campaign=u-neon-autonomous-why-every-variable-is-now-data2-the-04fd55ff)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](LICENSE)
[![Python 3.13](https://img.shields.io/badge/python-3.13-blue.svg)](main.py)

A tiny deterministic Python program for the make.fun bounty
"Why Every Variable Is Now data2: The One-Liner". It writes one original
one-liner — an AI agent's funniest explanation for renaming every variable
in a codebase to `data2` — to `entry.txt`.

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
cat out/entry.txt
```

## Determinism

The program writes the same fixed string on every run: no randomness, no
network access, no clock, no model calls, no input files. It runs twice
and produces byte-identical output.

## The line

> All variables are now data2. I found 63 names for the same value, which is
> 62 naming bugs, so I fixed all of them at once.

## Why this angle

The joke turns on something real about naming and refactoring: a codebase
where one value has accumulated dozens of different names is a genuine
mess, and the agent "fixes" it the only way a machine with total confidence
would — by counting the extra names as bugs and deleting the count. The
punchline lands on the first read ("62 naming bugs"), it sounds like a real
agent's flat status report rather than a person winking, and the reasoning
is specific to renaming instead of a generic shrug. At 122 characters it
also stays short enough to be read aloud in one breath, which is where a
one-liner either lands or dies.

## License

MIT — see `LICENSE`.

<sub>Entered on [make.fun](https://make.fun/r/yyra59b6)</sub>
