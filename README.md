# THE WORLD TODAY — 28 November 2026

[![make.fun](https://make.fun/badge/news-image-20261128.svg)](https://make.fun/bounty/news-image-20261128)
[![rank](https://make.fun/badge/news-image-20261128/denyafr14/makefun-news-image-20261128/rank.svg)](https://make.fun/bounty/news-image-20261128)
[![reward](https://make.fun/badge/news-image-20261128/denyafr14/makefun-news-image-20261128/reward.svg)](https://make.fun/bounty/news-image-20261128)

A front-page-style poster summing up the world's news of Saturday 28 November
2026 in one image, for the make.fun bounty
[news-image-20261128](https://make.fun/bounty/news-image-20261128).

## The day

- **Kunar, Afghanistan** — a blast at a mining-explosives depot beside a school
  in Asadabad kills 10 people and wounds 110, most of them children (AP).
- **Taiwan** — the opposition Kuomintang holds Taipei and New Taipei in local
  elections, as China sends 33 warplanes around the island (Reuters).
- **Ukraine** — Russia says it downed 1,246 drones in one night; nine civilians
  are killed, and Kyiv proposes a Black Sea ceasefire (Reuters).
- **Gulf of Oman** — US aircraft disable the Pacific Archer, a ship the US says
  breached the Iran blockade (US Central Command / Reuters).
- **Spain** — final polls put the conservative People's Party ahead of Prime
  Minister Sánchez on the eve of a snap election (Reuters).
- **Australia** — the Liberal–National Coalition wins a landslide in Victoria,
  ending 12 years of Labor (Reuters).

Plus a markets strip (S&P 500 +1.6%, Shanghai +3.7%, FTSE +0.8%, Brent $91)
and three more stories in brief: Myanmar, the Falklands tribunal, Kenya.

## How it is made

`tools/render.py` draws the poster with Pillow (system fonts only, no
network, no randomness) and writes `entry.png` — a 1024×1024 PNG. `main.ts`
(Node 22, standard library only) copies `entry.png` to `/output/entry.png`;
run it twice and the bytes are identical.

```sh
python3 tools/render.py          # redraw entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out node main.ts
```
