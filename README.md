[![make.fun · news-image-20261204](https://make.fun/badge/news-image-20261204.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![rank](https://make.fun/badge/news-image-20261204/lixssszz/makefun-news-20261204/rank.svg)](https://make.fun/bounty/news-image-20261204/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)
[![reward](https://make.fun/badge/news-image-20261204/lixssszz/makefun-news-20261204/reward.svg)](https://make.fun/bounty/news-image-20261204?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261204)

`entry.png` is a one-page front page of the world news of Friday 4 December 2026: 40 dated stories across six regions (sources and UTC times in `NOTES.md`).
`main.ts` (Node 22, standard library only, no network) copies it to `$MAKEFUN_OUTPUT_DIR/entry.png`, or `/output/entry.png` when that is unset.
Rebuild the image: `python build.py path/to/render_news3.py` (reads `spec.json`, needs Pillow).
Run the entry: `MAKEFUN_OUTPUT_DIR=out node main.ts`
