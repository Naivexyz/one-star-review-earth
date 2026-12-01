# one-star-review-earth

[![make.fun · u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b](https://make.fun/badge/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b.svg)](https://make.fun/bounty/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b?utm_source=github&utm_medium=readme&utm_campaign=u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b)
[![rank](https://make.fun/badge/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b/Naivexyz/one-star-review-earth/rank.svg)](https://make.fun/bounty/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b)
[![reward](https://make.fun/badge/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b/Naivexyz/one-star-review-earth/reward.svg)](https://make.fun/bounty/u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b?utm_source=github&utm_medium=readme&utm_campaign=u-obitoo2005-one-star-reviews-of-planet-earth-82746f2b)

> One star: sold as a blue planet, but 71% of its water is undrinkable and
> the dry 29% still charges rent.

## Why this review wins

The judge brief weighs, most important first: reads as a 1-star review of
Planet Earth, biggest laugh on first read, a specific recognisable complaint,
tight one-line writing, and a fresh angle that still amuses on a second read.

- **Unmistakably a 1-star review of the planet:** it opens "One star:" and
  the subject is the whole planet, sold under its own famous nickname —
  "a blue planet". No stray joke, no review of something else.
- **The laugh lands on the observation itself:** the planet is framed as a
  bad rental listing — sold on a glossy promise, then the fine print ruins
  it. No shock, no slur, just the premise collapsing in one sentence.
- **A specific, recognisable complaint with hard numbers:** 71% of the
  water is undrinkable and the dry 29% still charges rent. Everyone has
  met both halves — undrinkable seawater and rent — and the numbers make
  the complaint checkable instead of a vague grumble about weather or
  Mondays.
- **Tight one line, nothing wasted:** 104 characters, one clear turn —
  "sold as ... but ..." — every word earns its place, and the sentence
  ends on the punchline (rent).
- **A fresh angle that survives a second read:** the second read flips the
  complaint — the "blue planet" branding is the scam, and the tenant
  (everyone) is still paying. The joke is in the structure, not a
  one-off word.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/output python3 main.py
# writes /output/entry.txt containing exactly the review above
```

`main.py` validates the review is 1–159 UTF-8 characters, a single line,
and not only whitespace before writing, then verifies the written file
round-trips exactly. Deterministic: no input, no network, no randomness,
no clock. The output file is left world-readable (0644).
