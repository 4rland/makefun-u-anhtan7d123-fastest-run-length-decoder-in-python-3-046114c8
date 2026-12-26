# Fastest Run-Length Decoder in Python 3

[![make.fun · u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![rank](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/4rland/makefun-u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/rank.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)
[![reward](https://make.fun/badge/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/4rland/makefun-u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8/reward.svg)](https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8)

Entry for the make.fun bounty: https://make.fun/bounty/u-anhtan7d123-fastest-run-length-decoder-in-python-3-046114c8

`main.py` (Python 3, standard library only) reads the single file in
`/input`, decodes run-length pairs (a lowercase letter followed by a decimal
count, e.g. `a2a3` -> `aaaaa`), and writes the decoded string plus one LF to
`/output/<id>.out`. Locally it falls back to `./input` and `./output`.

Speed approach: no regex (its import and tuple churn lose); uniform
single-/two-digit counts are detected with C-level slice checks and expanded
from a precomputed cache (large single-digit inputs go through a
`memoryview` uint16 view with `map` + dict lookup, all in C); mixed widths
use a tight manual byte loop with a sentinel and cached expansions for
counts under 100.
