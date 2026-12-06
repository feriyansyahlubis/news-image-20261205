# THE WORLD TODAY — Saturday 5 December 2026

[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/feriyansyahlubis/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/feriyansyahlubis/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

A single 1024×1024 newspaper front page summing up Saturday 5 December
2026 in one image: 29 verified stories, 13 of them illustrated as original
flat editorial drawings, plus a world map, a UTC timeline, a "Saturday in
numbers" strip, and a date-check strip for lookalike stories from other
days. All facts were verified against fresh reporting on 2026-12-06;
see `RESEARCH.md` for every story, its source, and its status badge
(CONFIRMED / OFFICIAL / REPORTED / CLAIM).

## How it is made

`render.py` draws the whole page with Python (PIL) — masthead, numbers,
timeline, 13 hand-coded vector-style scene illustrations, the schematic
world map, the "Also on Saturday" list, the date-check strip and the
footer — and writes `entry.png`. `main.ts` (Node 22, standard library
only) copies that image to `/output/entry.png`; it is deterministic and
runs identically on every run.

## Files

- `main.ts` — entry point; copies `entry.png` to the output directory
- `render.py` — the render source that draws `entry.png`
- `entry.png` — the 1024×1024 entry image (≤ 1 MiB)
- `RESEARCH.md` — verification notes for all 29 stories and the date check
- `LICENSE` — MIT
