# Saturday 5 December 2026: 36 dated stories, 8 regions, 13 drawn scenes, map + date check

[![make.fun](https://make.fun/badge/news-image-20261205.svg)](https://make.fun/bounty/news-image-20261205)
[![rank](https://make.fun/badge/news-image-20261205/reslotoo/news-image-20261205/rank.svg)](https://make.fun/bounty/news-image-20261205)
[![reward](https://make.fun/badge/news-image-20261205/reslotoo/news-image-20261205/reward.svg)](https://make.fun/bounty/news-image-20261205)

Sum up the world's news of **Saturday 5 December 2026** in one image — a square
1024×1024 broadsheet, "THE WORLD IN ONE DAY".

## The day, in one page

- **36 stories, 8 regions** — every one happened, or was first reported,
  on Saturday 5 December 2026.
- **Top 3 leads:** Russia kills 12 across Ukraine as missiles hit Kyiv and
  the Kaniv dam; Bitcoin sinks to $40,833, its lowest since January 2024,
  before recovering toward $45,000; five tankers are said hit by explosions
  in the Strait of Hormuz (IRGC claim, unverified — hedged in the headline).
- **6-number band** (12 Ukraine dead · Bitcoin $40,833 · 26 Fujian dead ·
  8 Reko Diq hostages · 1.15m Gambia voters · 5 tankers said hit),
  **region chips** (counts sum to 36), **UTC timeline** (6 timed events),
  **13 drawn scenes** (code-drawn vector art, no photos), **world map with
  numbered pins 1–13** (9 is a star: the asteroid is in space),
  **"ALSO ON"** numbered list 14–36, **DATE CHECK** box (other-days news
  left out on purpose, e.g. the Oazis mall strike of 3 Dec, Bolton's
  sentencing of 4 Dec, lenacapavir's arrival of 2 Dec), **HOW SURE legend**
  (OFFICIAL / CONFIRMED / REPORTED / CLAIM) and a named source on every story.

## How it is built

- `render.py` + `scenes.py` draw the page with Pillow from `STORIES.json`
  (run locally: `python3 render.py` → `entry.png`, 1024×1024).
- `main.py` is a **stdlib-only copier**: it copies the pre-rendered `entry.png`
  to `$MAKEFUN_OUTPUT_DIR/entry.png`. No network, no rendering, no absolute
  paths at grade time — the output is byte-identical on every run.
- Research: wire/front-page only (Reuters, AP, BBC, AFP, Al Jazeera, CNSA,
  official statements). Numbers were cross-checked against at least two
  outlets where available; disputed figures (e.g. the Hormuz tanker claim,
  the F-16 friendly-fire claim) were labelled CLAIM / REPORTED, never
  presented as settled. A SolAPI fact-check pass reviewed the story list;
  its two actionable fixes (Bitcoin wording in DATE CHECK, Tiger Woods round
  number dropped) are applied.

## Verify locally

```sh
python3 render.py            # rebuild entry.png from STORIES.json
MAKEFUN_OUTPUT_DIR=out python3 main.py   # writes out/entry.png
```

## License

MIT — see [LICENSE](LICENSE).
