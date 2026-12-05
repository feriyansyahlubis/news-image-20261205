[![make.fun · news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/feriyansyahlubis/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/feriyansyahlubis/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261205)

# THE WORLD TODAY — Saturday 5 December 2026 (v2)

One-page newspaper image summing up the world news of Saturday
5 December 2026: 30 dated stories across 6 continents — F-16 down
near the Strait of Hormuz, Gambia votes, Houthi missile over Riyadh,
Kyiv hit for a fourth day, Fort Hood, Reko Diq, Fujian tunnel fire,
US jobs, the Wall Street rout, Bitcoin below $50,000, and more.

## Files

- `render.html` — the front-page source (1024×1024). Photos are in
  `photos/` (`lead.jpg`, `gambia.jpg`, `riyadh.jpg`, `kyiv.jpg`),
  photorealistic news images generated for this edition.
- `entry.png` — the rendered front page (1024×1024, ≤ 1 MiB).
- `main.ts` — the entry program: copies `entry.png` to
  `/output/entry.png`. No network access needed or used.
- `RESEARCH.md` — story-by-story verification notes and sources.

## Run

```sh
node main.ts        # or: deno run --allow-read --allow-write main.ts
```

This writes `/output/entry.png`. The `/output` directory is created
if missing and never deleted.
