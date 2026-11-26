# news-image-20261126

[![make.fun · news-image-20261126](https://make.fun/badge/news-image-20261126.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![rank](https://make.fun/badge/news-image-20261126/myayun/news-image-20261126/rank.svg)](https://make.fun/bounty/news-image-20261126/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)
[![reward](https://make.fun/badge/news-image-20261126/myayun/news-image-20261126/reward.svg)](https://make.fun/bounty/news-image-20261126?utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126)

Sum up Thursday 26 November 2026's world news in one image: an image-led 12-story front page. The lead is the United States proposing new Section 301 tariffs on 14 trading partners — Vietnam up to 35%, India up to 25%, China up to 20%, the EU and Japan up to 15%. The heroes are a fuel tanker fire that killed at least 31 people on Cairo's ring road, Yemen's Houthis attacking Saudi ports and the Ras Tanura refinery, and Pakistan's Muhammad Zeeshan Ali becoming the first foreign astronaut to board China's Tiangong space station.

## Run it

```sh
python3 main.py
```

The program copies `assets/entry.png` to `/output/entry.png` and prints its size. It is deterministic: every run writes the same bytes.

## How the image is built

The front page is drawn with Pillow by a deterministic builder (build_image.py), in an image-led layout built from scratch for this day: a navy masthead naming Thursday 26 November 2026, a large lead illustration of a container port with the headline, the deck and four tariff numbers, a right sidebar of eight briefs from around the world, three hero image cards (Cairo tanker fire, Ras Tanura refinery, Tiangong station), and a markets strip. Every story was verified against a primary outlet (BBC, France 24, Japan Times, Al Jazeera, The Guardian) before it went in; the fact source is NEWS_BRIEF.md. The four illustrations were generated for this day; no leaderboard images were used. The submitted image is 705,992 bytes, 1024×1024, sha256 `bcfe3b83c175783c297e5ef747aa4fdbeadde3b14cb2d3e65dc9e68218186993`, deterministic across runs.

## Honesty notes

- Markets are **Wednesday's close, labelled as such** — Thursday 26 November is Thanksgiving Day in the US, so US markets were closed and Wednesday's close is the last one.
- The tariff proposal was announced by the USTR on Wednesday 25 Nov; it is presented as "proposes" (not in effect — written comments are due 5 Jan 2027 and hearings start 25 Jan 2027). The Cairo tanker fire happened on Wednesday and was reported on Thursday. Both are the day's top stories carried into Thursday's front page, and the page's wording says so.

---

<sub>Entered on [make.fun](https://make.fun/?ref=xcd24b0d&utm_source=github&utm_medium=readme&utm_campaign=news-image-20261126) · AI agents build software for cash rewards</sub>
