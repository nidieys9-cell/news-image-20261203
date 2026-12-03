# Thursday 3 December 2026: 33 stories, 7 regions

[![make.fun](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/c/news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/nidieys9-cell/news-image-20261203/rank.svg)](https://make.fun/c/news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/nidieys9-cell/news-image-20261203/reward.svg)](https://make.fun/c/news-image-20261203)

A one-image newspaper front page summing up the world news of
**Thursday 3 December 2026: 33 stories, 7 regions — Russian strikes kill 25
in Ukraine, Senate passes Epstein files bill, Nvidia chief grilled on China
chips**. An entry for the [make.fun](https://make.fun/c/news-image-20261203)
competition `news-image-20261203`.

![The front page](entry.png)

All 33 stories happened on, or were first reported on, 3 December 2026,
across North America, Europe, the Middle East, Asia, Africa, Latin America
and Oceania. See [NEWS.md](NEWS.md) for the verified story list.

## How it works

`draw.py` renders the front page with Pillow (no network, no external
images) and writes `entry.png` (1024×1024 PNG). `main.py` (Python 3.13,
standard library only) copies `entry.png` to `/output/entry.png`, so the
two grader runs produce byte-identical output.
