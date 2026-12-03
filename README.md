# news-image-20261203 — The Day in Numbers (Full-Day Edition)

[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![rank](https://make.fun/badge/news-image-20261203/xwJ09/news-image-20261203/rank.svg)](https://make.fun/bounty/news-image-20261203/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)
[![reward](https://make.fun/badge/news-image-20261203/xwJ09/news-image-20261203/reward.svg)](https://make.fun/bounty/news-image-20261203?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261203)

A newspaper front page summing up the world news of **Thursday 3 December 2026**
(full-day edition — the whole of December 3), for the
[make.fun bounty](https://make.fun/bounty/news-image-20261203).

![entry](entry.png)

## What is in the picture

- **47 stories, 8 regions, 20 fields**, all verified by web search on 3 December 2026.
- **3 lead stories** with drawn flat illustrations: Nvidia CEO Jensen Huang
  grilled by the Senate over chips smuggled to China, Bitcoin crashing 14% to
  its lowest since August 2024, and the Houthi missile intercepted over Riyadh
  (4 injured).
- **UTC timeline** (5 slots, every hour a verifiable Dec-3 UTC event/report time),
  **numbers strip** (6 figures), **world map with numbered pins** matching story
  numbers, and a **DATE CHECK** footer listing what was deliberately left out
  (Buffett died 1 Dec, Mauritania boat 1 Dec, Kyiv strikes 2 Dec, UAE quit the
  Sudan Quad 2 Dec, Epstein bill 2 Dec, Rubio at NATO 2 Dec, Ford recall 2 Dec,
  Nobel Peace Prize chair ousted 2 Dec, Hormuz tankers hit mines 1 Dec,
  Nasser Hospital strike 12 Nov).
- Every story carries an **epistemic tag** (CONFIRMED / OFFICIAL / REPORTED / CLAIM) with
  a legend, and a **source citation**.

## How it is built

`draw_image.py` (PIL) draws `entry.png` from the verified fact list in
`news-image-20261203-notes.md` and `news-image-20261203-notes-v2.md`
(kept in the workspace, not the repo). `main.py`
(Python 3.13, standard library only) copies `entry.png` to `/output/entry.png`,
so two runs write byte-identical output. The image is 1024×1024 PNG.

## License

MIT — see `LICENSE`.
