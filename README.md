# World News in One Image — 27 November 2026

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/Matrix089/makefun-news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/Matrix089/makefun-news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A drawn news summary of Friday 27 November 2026: six stories from
around the world — the EU failing to agree a €45bn Ukraine loan, the
Kuwait drone attack, the Houthi strike on the Saudi Aramco refinery,
Congo's Ebola outbreak passing 12,000 cases, Thanksgiving storms cutting
power to 600,000 in the US, and New Zealand's deadlocked election.

Every story was reported on 27 November 2026 by at least two news
sources (AP, Reuters, Kyiv Post and the day's news roundups). The image
is drawn with PIL (`draw.py`): no photographs, no borrowed art, every
icon a plain geometric pictogram.

## Run it

```sh
python3 draw.py     # regenerates entry.png (1024x1024)
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

`main.py` copies `entry.png` to the output directory, so both grader
runs write identical bytes.

## License

MIT — see LICENSE.
