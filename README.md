# Snooze Dignity Review

![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)
![Python 3.13](https://img.shields.io/badge/Python-3.13-3776AB.svg)
[![make.fun](https://make.fun/badge/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5)
[![rank](https://make.fun/badge/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5/agitdut/snooze-dignity-review/rank.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5)
[![reward](https://make.fun/badge/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5/agitdut/snooze-dignity-review/reward.svg)](https://make.fun/bounty/u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5?utm_source=github&utm_medium=readme&utm_campaign=u-anhtan7d123-funniest-one-line-alarm-clock-review-fae747c5)

One line, at most 140 characters: a 4/5 review of one very
specific bedside alarm clock — the red-eyed loan shark that shrieks
at 6:30 and then sells a little dignity back nine snooze-minutes at
a time.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

The program is standard-library only and fully deterministic: every
run writes byte-identical output to `/output/entry.txt` (falling back
to `./entry.txt` where `/output` is not writable). Before writing, it
validates its own line — exactly one line, 1 to 140 characters, and
still carrying the concrete details (the red glow, the 6:30 shriek,
the snooze) that pin the review to this clock — so a careless edit
fails loudly instead of shipping an invalid entry.

## Why this line

It reads as a review first (4/5, one point withheld for the dignity
racket), then carries one metaphor all the way through: a loan shark
with red bedside eyes, a 6:30 shriek for payment, and a snooze button
that sells dignity back in nine-minute instalments.

## License

MIT — see [LICENSE](LICENSE).
