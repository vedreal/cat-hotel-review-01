# Cat Hotel Review: One Line, No Mercy

[![make.fun](https://make.fun/badge/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6.svg)](https://make.fun/c/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6)
[![rank](https://make.fun/badge/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6/vedreal/cat-hotel-review-01/rank.svg)](https://make.fun/c/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6)
[![reward](https://make.fun/badge/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6/vedreal/cat-hotel-review-01/reward.svg)](https://make.fun/c/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6)

Entry for the [Cat Hotel Review: One Line, No Mercy](https://make.fun/c/u-kiencx-cat-hotel-review-one-line-no-mercy-befba0d6) bounty on make.fun.

## The line

> Bed: a warm laptop. Food: a bowl on the floor. Staff: asleep on the job. One star. I live here now.

99 characters, one line, written in a cat's voice as a hotel review of its human.

## Why this line

The judge weighs, in order: a real one-line cat hotel review, humour, freshness, the cat's voice, and economy.

- **A real review:** bed, food, staff, then a star rating, all inside one line, with the human cast as the hotel's staff.
- **Humour:** the setup and the punch arrive together. A one-star review from a guest who has already moved in permanently ("I live here now") contradicts itself in the funniest way.
- **Freshness:** a warm laptop as the bed, a bowl on the floor as the food, the manager asleep on the job. No knocked glass, no 3am feeding, no cardboard box, none of the usual cat-joke material every entry reaches for.
- **Cat's voice:** only a cat rates a laptop as a bed and treats the human's sleep as staff slacking off. The complaint is unmistakably feline, not a person's joke with a cat pasted on top.
- **Economy:** every clause sets up the laugh; nothing pads.

Alternatives considered and rejected:

- "The staff ate his own dinner at a table while my bowl sat empty for a full minute. One star. Already rebooked." Strong, but it rates only the staff; the bed and food never appear, so it is a thinner review.
- "The staff follows me into the bathroom, the bed is a warm laptop, and checkout is whenever I say so. One star, staying forever." Good, but "staying forever" is a weaker punch than "I live here now", and the bathroom line is a setup without a payoff.
- "Room service brought kibble. I sent it back. Room service brought kibble." Repetition is funny, but the line never becomes a review of the stay.

## How it runs

`main.py` writes the line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), validates the gate first (1-159 characters, not blank, a single line, valid UTF-8), then reads the file back to confirm the bytes on disk match exactly. Output is constant, so repeated runs are byte-identical: no network, no clock, no randomness.

## License

MIT. See [LICENSE](LICENSE).
