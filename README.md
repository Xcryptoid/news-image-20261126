# The World in One Day: 50 stories of Thursday 26 November 2026

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![make.fun rank](https://make.fun/badge/news-image-20261126/Xcryptoid/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![make.fun reward](https://make.fun/badge/news-image-20261126/Xcryptoid/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

One image summing up the world's news of Thursday 26 November 2026:
a header naming the day, three lead stories, and a 47-item UTC timeline
— 50 stories in all, from the first hours of the day to the last.

- **Lead stories:** US tariffs on 14 economies draw fire from China and the
  EU; 31 dead in the Cairo Ring Road tanker fire; a nor'easter postpones
  the 100th Macy's Thanksgiving parade — the first time in its history.
- **Timeline:** 47 more stories, hour by hour in UTC, tagged by region —
  Europe, the Americas, the Middle East, Asia, tech, sport and the wider
  world — from Asian markets rebounding after the Wall Street rout to
  gold near $3,600 as Gulf shipping fears lift prices.

## How it works

`entry.png` (1024×1024, under 1 MiB) is pre-rendered by `render.py`
(Pillow) from the sourced stories of the day. `main.py` is a Python
standard-library-only copier: it copies `entry.png` into
`$MAKEFUN_OUTPUT_DIR/entry.png`, so the entry runs with no network and
writes byte-identical output on every run.

## Run it

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 -P -s main.py
```
