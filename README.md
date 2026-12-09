[![make.fun](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed.svg)](https://make.fun/c/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![Rank](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/nonicon/DiffEnvironmentsFirst/rank.svg)](https://make.fun/c/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)
[![Reward](https://make.fun/badge/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed/nonicon/DiffEnvironmentsFirst/reward.svg)](https://make.fun/c/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed)

# Diff Environments First

The One-Sentence Debugging Rule — an entry for the
[make.fun bounty](https://make.fun/c/u-makoyo-del-the-one-sentence-debugging-rule-b76110ed).

## The rule

> When code works on your machine but fails in production, diff the
> environments first — versions, variables, config — before touching a
> single line of code.

## Why this rule

"Works on my machine" is one of the most common and most expensive debugging
traps in real incidents. The code did not change between the two machines —
the environment did. The rule names that exact trap (environment drift) and
hands over a concrete, same-day move: diff the environments first, checking
the three things that drift most often — dependency versions, environment
variables, and config — before spending a minute editing code that was never
broken.

## How it works

`main.py` writes the rule (a single sentence, 155 characters) to
`/output/entry.txt`. It uses only the Python standard library and reads
nothing from the network, the git history, or any file it does not ship.

```sh
python3 main.py            # writes /output/entry.txt
OUTPUT_DIR=/tmp/out python3 main.py   # writes /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
