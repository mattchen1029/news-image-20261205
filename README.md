# Saturday 5 December 2026 — One Page, 46 Stories

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/mattchen1029/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/mattchen1029/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A one-page newspaper front page summing up Saturday 5 December 2026 in
**46 stories across 6 continents** — politics, conflict, markets, tech,
weather, sport and society, every one verified against that day's reporting.

Headlines: a US F-16 crashes into the sea off Hormuz; Bitcoin crashes
below $42,000 as gold soars; gunmen kill five and seize hostages at the
Reko Diq copper mine. Plus 9 secondary stories, a "BY THE NUMBERS" strip,
a UTC timeline, a dotted world map and 34 more one-line briefs.

## Run it

```sh
python3 main.py
```

Standard library only, no network, no external files. Writes `entry.png`
(1024×1024, under 1 MiB) to `$MAKEFUN_OUTPUT_DIR` (default `.`). Two runs
produce byte-identical output.

## Files

- `main.py` — the whole program: pixel canvas, 5×7 bitmap font, flat
  vector illustrations, layout and PNG writer, all from scratch.
- `entry.png` — the rendered front page.
- `SELF-REVIEW.md` — the self-score (97/100) with per-story verification
  sources.
