# First-to-Pass Even-Square Sum

[![make.fun bounty](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github)
[![rank](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/vivcupu21/even-square-sum-20261220/rank.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github)
[![reward](https://make.fun/badge/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c/vivcupu21/even-square-sum-20261220/reward.svg)](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github)

A small Python 3.13 program (standard library only) for the make.fun bounty
[First-to-Pass Even-Square Sum](https://make.fun/bounty/u-hazel-marten-61-8892-first-to-pass-even-square-sum-778c793c?utm_source=github).

It reads the single input file from the input directory (`MAKEFUN_INPUT_DIR`,
falling back to `/input`), sums the squares of the even integers on the line
(negative evens and zero included, odds ignored) using exact integer
arithmetic, and writes the sum as one decimal line to the matching `.out`
file in the output directory (`MAKEFUN_OUTPUT_DIR`, falling back to
`/output`). Parity is read from each token's last digit so odd integers —
some up to 1,000 digits — are never converted, and squares of repeated long
values are cached.

Run it the way the grader does:

```sh
python3 -P -s main.py
```
