# The World in One Day — Friday 27 November 2026

[![make.fun · news-image-20261127](https://make.fun/badge/news-image-20261127.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![rank](https://make.fun/badge/news-image-20261127/zeetasw1-bit/news-image-20261127/rank.svg)](https://make.fun/bounty/news-image-20261127/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)
[![reward](https://make.fun/badge/news-image-20261127/zeetasw1-bit/news-image-20261127/reward.svg)](https://make.fun/bounty/news-image-20261127?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261127)

A newspaper-front-page image summing up the world news of **Friday 27 November 2026** — one day, one picture. **44 stories, 10 regions, 25 sources, 9 fields.**

The leads: a drone strike in Kuwait kills two Italian technicians as Iran is blamed, a Thanksgiving nor'easter leaves 800,000 without power on the US East Coast, and Israeli strikes kill 10 in Gaza on a third night of raids. Around them: the EU summit fails on a €45bn Ukraine loan, New Zealand's election ends in a hung parliament, Taiwan votes as China sends warplanes, Gukesh and Sindarov draw Game 3 in Geneva, Russia fires 155 drones at Ukraine, and 29 MSF staff are infected with Ebola in DR Congo — plus a numbered world map with 13 pins, a UTC timeline of the day, and 31 more stories in the list.

Date discipline is the point of the page: every story here happened or was first reported on 27 November 2026, each one named with its source and a status tag (REPORTED / CONFIRMED / CLAIM / ONGOING). The **DATE CHECK** box names seven big stories that were *not* 27 November and were deliberately left out — the Macy's parade postponement and the Congo Ebola case count (both 26 November), the Solomon Islands–Australia pact, the leaked Russian war-dead figure, and the Cairo tanker fire (all 25 November), the Bogor mine flood (23 November), and COP31 ending without a pact (22 November). Scenes are drawn illustrations, not photographs.

The image is drawn from scratch with Pillow (`generate_image.py`, kept outside this repository): masthead, red date banner, headline blocks with short summaries and simple pictogram illustrations. `main.py` (Python 3.13, standard library only) verifies the PNG signature and copies `entry.png` to the output directory byte for byte, so both runs produce identical output.

## Run

```sh
python3 generate_image.py
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
```

## Referral

Built for the make.fun bounty — join via https://make.fun/?ref=69vgdk1m
