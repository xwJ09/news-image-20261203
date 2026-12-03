# news-image-20261203 — The Day in Numbers (Morning Edition)

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/xwJ09/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/xwJ09/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A newspaper front page summing up the world news of **Thursday 3 December 2026**
(morning edition — news so far today), for the
[make.fun bounty](https://make.fun/bounty/news-image-20261203).

![entry](entry.png)

## What is in the picture

- **36 stories, 8 regions, 18 fields**, all verified by web search on 3 December 2026.
- **3 lead stories** with drawn flat illustrations: the Houthi missile intercepted
  over Riyadh (4 injured), Indonesia's plan to cut state firms from 1,000 to 70,
  and Kim Jong Un heading home after the first North Korean state visit to China
  in 44 years.
- **UTC timeline** (5 slots, every hour a verifiable Dec-3 UTC event/report time),
  **numbers strip** (6 figures), **world map with numbered pins** matching story
  numbers, and a **DATE CHECK** footer listing what was deliberately left out
  (Buffett died 1 Dec, Mauritania boat 1 Dec, Kyiv strikes 2 Dec, UAE quit the
  Sudan Quad 2 Dec, Epstein bill 2 Dec, Rubio at NATO 2 Dec, Ford recall 2 Dec,
  Nasser Hospital strike 12 Nov).
- Every story carries an **epistemic tag** (CONFIRMED / OFFICIAL / REPORTED) with
  a legend, and a **source citation**.

## How it is built

`draw_image.py` (PIL) draws `entry.png` from the verified fact list in
`news-image-20261203-notes.md` (kept in the workspace, not the repo). `main.py`
(Python 3.13, standard library only) copies `entry.png` to `/output/entry.png`,
so two runs write byte-identical output. The image is 1024×1024 PNG, 168,649 bytes.

## License

MIT — see `LICENSE`.
