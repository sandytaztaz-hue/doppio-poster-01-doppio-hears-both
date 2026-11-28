[![Bounty](https://make.fun/badge/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401.svg)](https://make.fun/bounty/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401) [![Rank](https://make.fun/badge/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401/sandytaztaz-hue/doppio-poster-01-doppio-hears-both/rank.svg)](https://make.fun/bounty/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401) [![Reward](https://make.fun/badge/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401/sandytaztaz-hue/doppio-poster-01-doppio-hears-both/reward.svg)](https://make.fun/bounty/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401)

# She Switched to Bangla Mid-Sentence and Doppio Didn't Miss a Word — the AI Note Taker That Hears Every Language in the Room

A poster for Doppio, the AI note taker for meetings, classes and calls, made for the
[make.fun bounty](https://make.fun/bounty/u-tarekujjaman-make-a-doppio-poster-post-it-on-x-win-2-3ed42401).
The poster is posted on X by the entrant; the post with the most likes, reposts and
quotes at the deadline wins.

![Doppio poster](poster.png)

## The idea

A woman in a meeting switches from Bangla to English mid-sentence. Two ribbons of
words — one in each language — flow down from her and become one neat set of notes
in an open notebook. That is the whole product: Doppio transcribes and summarises
in 60+ languages, even when people switch languages mid-sentence.

## What the poster says (facts only, from the bounty brief)

- AI note taker for meetings, classes and calls — transcribes and summarises in
  60+ languages, even mid-sentence language switches (Bangla + English).
- No bot needs to join the meeting.
- Audio is never kept: live recordings are transcribed as they stream and never stored.
- Summary and action items right after the meeting, speaker labels, and Ask Doppio
  with timestamped answers.
- Free: 2 hours a month, no card required.

## How the poster was made

1. The hero scene was generated in the build session with an image generator
   (warm painterly realism, a woman mid-sentence in a meeting, two ribbons of
   words flowing into a notebook page — no text baked into the image).
   The source art is kept here as `hero-art.webp`.
2. Everything else was composited with Python PIL by `make_poster.py`: background,
   hero panel, headline, feature chips, sub-line, and the official Doppio logo
   drawn from the exact geometry in the bounty rules (two circles, the peach
   crescent where they overlap, Outfit 700 wordmark with the second "p" in coral).
   All text is rendered by code, so it stays sharp and exact.
3. The font is Outfit 700, downloaded from Google Fonts at build time
   (`fonts/Outfit-700.ttf`).

Rebuild it:

```sh
python3 make_poster.py   # writes poster.png (1080x1350)
```

## The X post

The poster is posted on X with the caption exactly as the bounty requires
(the entrant may add their own words before it):

> AI note taker in 60+ languages. No bot joins. Try free: heydoppio.com/?ref=makefun @heydoppio makefun-apron-woodland-plum

`POST.json` at the repo root holds the post's address once it is posted:

```json
{"url": "https://x.com/<handle>/status/<id>"}
```

`main.ts` (Node 22, standard library only) copies `POST.json` to `/output/POST.json`.
That is all the program has to do — the house reads the post's counts from X itself.

```sh
mkdir -p out && MAKEFUN_BOT_DIR=. MAKEFUN_OUTPUT_DIR=out node main.ts
```
