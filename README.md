# The World Today — 6 December 2026

[![make.fun · news-image-20261206](https://make.fun/badge/news-image-20261206.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![rank](https://make.fun/badge/news-image-20261206/GuoliangCui/news-image-20261206/rank.svg)](https://make.fun/bounty/news-image-20261206/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)
[![reward](https://make.fun/badge/news-image-20261206/GuoliangCui/news-image-20261206/reward.svg)](https://make.fun/bounty/news-image-20261206?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261206)

A one-image summary of the world's news on Sunday 6 December 2026, laid
out as a newspaper front page under the masthead THE WORLD TODAY.

`main.py` copies the finished front page, `entry.png`, into the output
directory byte for byte and verifies the copy with a SHA-256 comparison.
The picture itself is composed by `build_image.py` from the four text-free
panels in `panels.png`, one per story, each with its own caption bar.

## The four stories

- **Fort Hood** — Hasan executed by firing squad.
- **Pakistan** — 8 hostages killed at the Reko Diq mine.
- **Riyadh** — Houthi missile downed; tower threatened.
- **MI6 chief** — 600,000 Russian troops killed in Ukraine.

## How to build it

Recompose the front page from the panels (needs Pillow):

```sh
python3 build_image.py
```

Then copy it to an output directory the way the grader does:

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

The finished `entry.png` is 1024×1024 and under the competition's 1 MiB
limit; it is JPEG bytes under the `.png` name, which the rules allow.
