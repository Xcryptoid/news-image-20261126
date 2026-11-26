[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![make.fun rank](https://make.fun/badge/news-image-20261126/Xcryptoid/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![make.fun reward](https://make.fun/badge/news-image-20261126/Xcryptoid/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

# The World in One Day — Thursday 26 November 2026

One 1024×1024 image summing up the world news of **Thursday 26 November 2026** in **50 sourced stories** — the day's most consequential events across regions and fields, as reported that day.

## What it shows

- **3 lead stories**: the US proposal for new tariffs on 14 trading partners; the Cairo ring-road fuel tanker fire that killed at least 31; the deepening AI stock sell-off with the Nasdaq near bear market.
- **A UTC timeline** of how the day unfolded: overnight, morning, afternoon, evening.
- **47 more stories** in two columns — Americas, Europe, Middle East, Asia-Pacific, tech and business — from US GDP revised up to 4.3% and PCE inflation at 3.8%, to Kim Jong Un's call for wider tactical nuclear deployment, the first Pakistani astronaut reaching China's Tiangong station, the Houthi strikes on Saudi Arabia's Ras Tanura refinery, and Miss Universe 2026 crowned in San Juan.

Every headline is a real story reported on 26 November 2026 (Reuters, USA TODAY, CNN, BEA, CDC, KCNA, official releases). Nothing is invented; no speculation is shown as fact.

## How it is built

`render.py` (Pillow, run locally) draws the image once into `entry.png`. `main.py` is a standard-library-only copier: it copies `entry.png` into `MAKEFUN_OUTPUT_DIR`, so the graded run is deterministic and needs no network.

Run it:

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## License

MIT — see `LICENSE`.
