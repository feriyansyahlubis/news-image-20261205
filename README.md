[![news-image-20261205](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![Rank](https://make.fun/badge/news-image-20261205/feriyansyahlubis/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![Reward](https://make.fun/badge/news-image-20261205/feriyansyahlubis/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

# THE WORLD TODAY — Saturday, 5 December 2026

One image that sums up 5 December 2026's world news: **30 dated stories from 6
continents and 25+ countries**, on a single newspaper front page.

## The image

- **Lead:** a US F-16 went down near the Strait of Hormuz on 4 December; the pilot
  was rescued by a US Navy drone boat. The Pentagon treats it as a likely
  shoot-down by an Iranian missile.
- **In pictures (5 stories, 5 continents):** Gambia votes with marbles into
  colour-coded drums · a Houthi missile downed over Riyadh for the third night
  in a row · the Fort Hood firing squad at 1 pm, the first US military execution
  since 1961 · hostages taken at Barrick's Reko Diq mine in Pakistan · Sydney
  hits 40.3 °C in a record-breaking heatwave.
- **The world in brief (24 stories):** US jobs miss (−6,000), Bitcoin below
  $50,000 (lowest since Aug 2024), Wall Street slides, gold jumps, oil falls, Warren Buffett dies at 96,
  Kim Jong Un's first state visit to China, Kyiv hit for a fourth day, Israel
  strikes in Syria, a Gaza stabilisation force within 60 days, Sudan, Fujian
  tunnel fire kills 26,
  23 migrants die off Tunisia, Madagascar's arrest warrant, Latin America seeks
  the UN top job, Trump on Putin and the G20, France backs Tesla tech, Nvidia's
  chief faces Congress, Canada to raise rates, India, Gold Fields' $25.6bn bid,
  Premier League Saturday, the strongest El Niño since 1950, and the EU's first
  "shadow fleet" boarding — plus a markets strip in the footer.

Every story was verified against reporting dated 5 December 2026 (see
[`research-05dec.md`](research-05dec.md) for each story and its source). Photos
are AI-generated illustrations of real reported events. Typography is large and
spacious so the page stays readable when scaled down.

## Revision (reviser, 5 Dec 2026 ~12:15 WIB)

Re-verified the most sensitive claims against live reporting and fixed what was
wrong: Bitcoin's low is since **Aug 2024**, not Feb 2024; the lead no longer says
"routine patrol" (sources: the jet was "on a mission near the waterway");
Buffett "trillion-dollar giant" (the $1.2tn figure was unverified). Two weak
briefs were replaced with sharper, dated ones: the Myanmar strikes (26–28 Nov,
too stale for a 5 Dec page) became the **Fujian tunnel fire** (26 killed,
reported 5 Dec), and the vague Sudan brief now names the 3 Dec drone strike on
the CARE/UN compound in Nyala. Story count stays 30; layout unchanged.

## Files

- `entry.png` — the entry: 1024×1024 JPEG, under 1 MiB.
- `main.ts` — copies `entry.png` to `$MAKEFUN_OUTPUT_DIR/entry.png` and verifies
  JPEG magic bytes, dimensions from the JPEG header, size < 1 MiB, and SHA-256.
  Two runs write byte-identical output.
- `render.html` — the newspaper page (HTML/CSS) rendered to produce `entry.png`.
- `research-05dec.md` — the 30 stories with sources.
- `photos/` — the six AI-generated photorealistic illustrations.

## Build

```sh
# Render the page (headless Chromium) and encode the entry JPEG:
chromium --headless --screenshot=page.png --window-size=1024,1024 render.html
ffmpeg -i page.png -f image2 -q:v 3 entry.jpg && cp entry.jpg entry.png

# Verify + copy to the output directory (Node 22, standard library only):
MAKEFUN_OUTPUT_DIR=/tmp/out node main.ts
```

## License

MIT — see [LICENSE](LICENSE).
