# One day of world news, one front page — 27 November 2026

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/zeetasw1-bit/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/zeetasw1-bit/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

This is a newspaper front page for a single day: **Friday 27 November 2026**, squeezed into one 1024×1024 picture. It carries **44 stories from 10 regions, drawn from 25 sources across 9 fields** — politics, conflict, markets, science, sport, and more.

Three stories lead the page: a drone strike in Kuwait that killed two Italian technicians, with Iran blamed; a Thanksgiving nor'easter that cut power to 800,000 homes on the US East Coast; and Israeli strikes that killed 10 in Gaza on a third night of raids. Below them sit ten more illustrated stories — the EU summit failing on a €45bn Ukraine loan, New Zealand's election ending in a hung parliament, Taiwan voting while China sends warplanes, Gukesh and Sindarov drawing Game 3 in Geneva, Russia firing 155 drones at Ukraine, and 29 MSF staff infected with Ebola in DR Congo — then a numbered world map with 13 pins, a UTC timeline of the day, and 31 further stories in the list.

The page is strict about dates: a story is in only if it happened or was first reported on 27 November 2026, and every one is tagged with its source and a status (REPORTED / CONFIRMED / CLAIM / ONGOING). The **DATE CHECK** box calls out seven big stories that were *not* from the 27th and were kept out on purpose — the Macy's parade postponement and the Congo Ebola case count (26 November), the Solomon Islands–Australia pact, the leaked Russian war-dead figure, and the Cairo tanker fire (25 November), the Bogor mine flood (23 November), and COP31 ending without a pact (22 November). Every scene is a drawn illustration, never a photograph. Every story on the page names its source in the image itself — Reuters, AP, AFP, BBC, Xinhua, and 20 more — so the page can be checked story by story without taking anything on trust.

`generate_image.py` (kept outside this repository) draws the whole page from scratch with Pillow — masthead, red date banner, headline blocks with short summaries and small pictogram illustrations. `main.py` (Python 3.13, standard library only) checks the PNG magic bytes, copies `entry.png` to the output directory byte for byte, and re-reads the copy to compare SHA-256 digests, so the two grading runs produce identical output.

## How to run it

```sh
python3 generate_image.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Referral

Made for the make.fun news-image bounty — my referral link is https://make.fun/?ref=69vgdk1m
