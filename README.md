# Sunday 6 December 2026 — The World in One Day

[![make.fun](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206)
[![make.fun](https://make.fun/badge/news-image-20261206/albertod12-ops/news-image-20261206-v6/rank.svg)](https://make.fun/bounty/news-image-20261206)
[![make.fun](https://make.fun/badge/news-image-20261206/albertod12-ops/news-image-20261206-v6/reward.svg)](https://make.fun/bounty/news-image-20261206)

One front page summing up Sunday 6 December 2026 in 36 verified stories,
rendered with Pillow from 13 drawn scenes, on a newspaper-cream paper
theme with a real world map.

Bounty: [news-image-20261206 on make.fun](https://make.fun/bounty/news-image-20261206)

## What it is

A 1024×1024 front page: navy masthead, KPI strip of 6 numbers, three
hero cards (Fort Hood, Reko Diq, China space test), a 10-card grid of
stories 4–13, a real world map (equirectangular, true coastlines) with
pins 1–13, 23 numbered briefs (14–36), a red EXCLUDED box for stories
that happened on earlier days, and a footer legend. Every numbered story
happened or was first reported on Sunday 6 December 2026 (UTC).

## Run

```sh
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` (Python 3.13, standard library only) copies the committed
`entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png`. It runs twice on the
grader and both runs write the same bytes. It never removes the output
directory itself.

## Build

Rendered locally with Pillow from the story lock and drawn scenes
(AI-generated illustrations, not photos of the events). The repository
ships the finished `entry.png` and the copy-only `main.py`.
