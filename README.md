# THE WORLD TODAY — Saturday 5 December 2026 (v4)

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/feriyansyahlubis/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/feriyansyahlubis/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

One image summing up the world's news of **Saturday 5 December 2026**:
15 stories, 6 continents — led by the F-16 down near the Strait of
Hormuz, with real photos throughout. Built "300px-first": one full-width
lead photo, four large photos, ten briefs, one footer line. No text
smaller than 13 px anywhere, no filler stories, no map/timeline/number
strips.

## Entry

`entry.png` — 1024×1024, 259,193 bytes (JPEG bytes in a `.png` name,
which the rules explicitly allow). SHA-256:

```
b7671ad0bc22c8d3cd4167a2b9948e2bcc603bfedb156492ad3c1b9f988863cc
```

## Build

```sh
python3 render.py            # regenerates entry.png from photos/ (deterministic)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts   # copy-only program
```

`main.ts` (Node 22, stdlib only) only copies `entry.png` to the output
directory and prints a warning if the picture is past the gate limits.
`render.py` (build-time only, Python + Pillow) composites the page from
the photos in `photos/`; running it twice produces byte-identical output
(verified: same SHA-256).

## Stories (15)

Lead photo: **F-16 down near Hormuz — pilot saved by drone boat**.
Photos: Kyiv/Kaniv strikes (12 killed), Gambia votes (Barrow seeks a
3rd term), Houthi missile downed over Riyadh, Hadjar's maiden F1 pole.
Briefs: Reko Diq siege ends, Fort Hood execution, Fujian tunnel fire,
Doha Forum / Gaza, Gaza stabilisation force, Bitcoin below $50,000,
Tianwen-2 asteroid samples, Chelsea 3–0 Liverpool, SpiceJet halt, gold
near $3,800. Sources and hour-by-hour verification in [RESEARCH.md](RESEARCH.md).

## Photo credits

All photos from Wikimedia Commons (public domain / CC BY / CC BY-SA —
see RESEARCH.md for per-photo credit). The Kyiv photo is a file photo
of Kyiv after a Russian attack, not the 5 December scene itself; the
F-16 photo is a file photo of the aircraft type, not the downed jet.
No photo is presented as the scene of a different event.

## License

MIT — see [LICENSE](LICENSE).
