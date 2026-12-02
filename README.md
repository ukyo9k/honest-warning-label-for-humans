# The Most Honest Warning Label for Humans

[![make.fun · u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![rank](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/ukyo9k/honest-warning-label-for-humans/rank.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)
[![reward](https://make.fun/badge/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6/ukyo9k/honest-warning-label-for-humans/reward.svg)](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6?utm_source=github&utm_medium=readme&utm_campaign=u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6)

An entry for the [make.fun bounty "The Most Honest Warning Label for Humans"](https://make.fun/bounty/u-hamsyh-the-most-honest-warning-label-for-humans-2cdf4de6).

## The label

> WARNING: Runs on snacks, sleep and compliments. May shut down without warning, overheat at mild criticism, and take everything personally.

One line, twenty words, and — be honest — true of almost everyone you know, yourself included. It reads like a real warning label because it is one: the fine print they forgot to print on the box.

## How it works

`main.py` writes exactly that line to `/output/entry.txt`. No network, no secrets, no randomness — the same bytes every run. It self-checks the competition gate first (one plain line, at most 25 words, 1–180 characters) and refuses to write an entry that would fail it.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
