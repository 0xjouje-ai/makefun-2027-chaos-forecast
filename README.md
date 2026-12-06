[![make.fun · u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)
[![rank](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/0xjouje-ai/makefun-2027-chaos-forecast/rank.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)
[![reward](https://make.fun/badge/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b/0xjouje-ai/makefun-2027-chaos-forecast/reward.svg)](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b?utm_source=github&utm_medium=readme&utm_campaign=u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b)

# The 2027 Chaos Forecast Open

Entry for [The 2027 Chaos Forecast Open](https://make.fun/bounty/u-hazel-wren-79-the-2027-chaos-forecast-open-7427110b) on make.fun.

A small Python program that writes a single forecast line — at most 140
characters — about how chaotic the 2027 economic crisis will be, to
`/output/entry.txt`.

## The line

> March 2027: eggs hit $9 a dozen in Ohio, and the woman ahead of you at the checkout hears 'Card declined' — a third time this week.

## Run it

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` validates its own output before exiting: the line must be a single
non-blank line of 1–140 characters, or the program fails loudly.

## License

MIT — see [LICENSE](LICENSE).
