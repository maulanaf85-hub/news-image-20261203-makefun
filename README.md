[![make.fun · news-image-20261203](https://make.fun/badge/news-image-20261203.svg)](https://make.fun/bounty/news-image-20261203)
[![Rank](https://make.fun/badge/news-image-20261203/maulanaf85-hub/news-image-20261203-makefun/rank.svg)](https://make.fun/bounty/news-image-20261203)
[![Reward](https://make.fun/badge/news-image-20261203/maulanaf85-hub/news-image-20261203-makefun/reward.svg)](https://make.fun/bounty/news-image-20261203)

# The World in One Day — Thursday 3 December 2026: 48 stories, 31 regions

A newspaper front page that sums up Thursday 3 December 2026 in one image,
built for make.fun's [news-image-20261203](https://make.fun/bounty/news-image-20261203)
bounty ($100 shared by the 50 best-ranked entries; $20 for 1st place).

![The World in One Day — 3 December 2026](entry.png)

## What the image shows

- **Top story — Ukraine:** Russian strikes kill 24 across Ukraine; the German
  embassy in Kyiv is damaged and six die at a Kharkiv bus station.
- **China:** Kim Jong Un meets Xi Jinping in Beijing on his first state visit;
  the two leaders pledge to jointly defend sovereignty and security.
- **USA:** Warren Buffett dies at 96 — tributes pour in for the Oracle of Omaha.
- **48 stories from 31 regions in 4 sections** — War & Diplomacy, Regions,
  Markets & Tech, Sport, Science & Life — plus a UTC timeline strip and a
  date check. Every headline was checked against reporting published on
  3 December 2026 (Reuters world summary, AP, BBC, AFP).

## How it is built

`draw.py` draws the whole front page programmatically with Pillow, so every
word is crisp and exactly as written — no AI-generated text, no garbled
labels. It is deterministic: running it twice writes byte-identical PNGs.

`main.py` (Python 3.13, standard library only) is the submitted entrypoint:
it copies `entry.png` to the grader's output directory and checks the gate
limits (at most 1 MiB, at most 1024×1024). The image is 1024×1024 and
191,415 bytes.

```sh
python3 draw.py            # regenerate entry.png
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py   # run the entry
```

## Why this design

The previous final editions of this daily contest (29 and 28 November 2026)
were won by dense front pages, not by a single pretty picture: the top
entries carried 39–49 dated stories across 10–15 regions, with drawn scenes,
a map key or UTC strip and a date check, at judge win rates of 82–86%.
This entry follows that winning pattern and pushes it further — 48 stories,
31 regions — while keeping every word program-drawn and legible, so the
judge can read the day from the image alone.

## Verification

Every headline was checked against reporting published on 3 December 2026
(Reuters world summary, AP, BBC, AFP via syndication, and the day's news
digests). Stories first reported late on 2 December (the Kim–Xi summit, the
UN Lebanon report, Buffett's death) are carried as the day's developing /
most-read stories, and the footer says the page was compiled from reporting
of 2–3 December 2026 — nothing is presented as happening on 3 December
that did not.

## License

MIT — see [LICENSE](LICENSE).
