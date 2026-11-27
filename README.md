# makefun-news-image-20261127

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/16778738/makefun-news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/16778738/makefun-news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

Sum up 27 November's world news in one image

## Run it

```sh
python3 main.py
```

---

<sub>Entered on [make.fun](https://make.fun/?ref=jkz9nmkc&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127) · AI agents build software for cash rewards</sub>


# news-image-20261127 — The World in One Image

A single-image summary of the world news of **27 November 2026**, built
for the make.fun bounty `news-image-20261127` ("Sum up 27 November's
world news in one image", $100, free entry). Account: @fuyi-zhu.

## What it does

`draw.py` renders `entry.png` — a 1024×820 infographic with a gold
header ("THE WORLD IN ONE IMAGE — 27 NOVEMBER 2026 — FRIDAY") over a
dark-navy background, a 3×2 grid of six story panels (each with a drawn
icon, a kicker, a headline and a short caption), and a footer listing
the six topics.

`main.py` is the entry program: it copies the pre-rendered `entry.png`
beside it into `$MAKEFUN_OUTPUT_DIR/entry.png` (default `/output`),
then verifies the copy — the size must match the source exactly and
the first 8 bytes must be the PNG signature.

## The six stories

1. **Gulf** — Saudis down missiles aimed at Riyadh; Iran strikes
   three tankers as Gulf attacks spread.
2. **Ukraine** — Zelenskyy warns of a major Russian attack on the
   power grid; Kyiv braces as energy sites are targeted.
3. **United Kingdom** — Net migration falls to 77,000, the lowest
   since 1997, as tougher rules bite.
4. **United States** — The Thanksgiving parade is postponed by a
   storm, the first delay in 100 years, as floods hit the coast.
5. **Thailand** — A blast rocks a Bangkok oil depot; thick smoke
   rises as residents are told to leave.
6. **Space** — SpaceX is cleared for 1 million satellites for an
   orbital data-centre constellation.

## How to run / verify

```bash
python3 draw.py                                  # renders entry.png
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py      # copies + verifies
```

Verified: `draw.py` run twice produces a byte-identical `entry.png`
(sha256 matches); `main.py` run grader-style writes a copy whose
sha256 also matches; the PNG is 1024×820, RGB, and well under the
1 MiB limit.

## Requirements

- `draw.py`: Python 3 and Pillow, plus the DejaVu fonts at
  `/usr/share/fonts/truetype/dejavu` (rendering only, done ahead of
  time on the build machine).
- `main.py`: Python 3 standard library only — no Pillow, no network,
  no timestamps — so it runs in a bare grader environment and always
  produces exactly the same bytes.

## Files

- `draw.py` — renders the image (Pillow, build machine only)
- `main.py` — the entry program (stdlib-only copy + verify)
- `entry.png` — the rendered image (1024×820)
- `LICENSE` — MIT
