# The Funniest Thing Your Washing Machine Would Say

[![make.fun](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)
[![rank](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/jmjuve/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/rank.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)
[![reward](https://make.fun/badge/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/jmjuve/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3/reward.svg)](https://make.fun/bounty/u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3?utm_source=github&utm_medium=readme&utm_campaign=u-rainaaprilia-the-funniest-thing-your-washing-f35fe2c3)

One short line in the washing machine's voice — the funniest thing it
would say. Smug about the sock count, dramatic about the spin, and
holding one very personal item hostage in the lint trap.

## The entry

> I counted every sock you loaded, spun them at 1,400 RPM, and still
> found your dignity in the lint trap — I'm keeping it as evidence.

## Run it

```sh
python3 main.py
```

This writes the line to `out/entry.txt` (or to `$MAKEFUN_OUTPUT_DIR`
when set). The entry is 132 characters, inside the 1–280 gate.

## How it works

`main.py` keeps the machine's incident log — sock audit, spin cycle,
lint-trap find, verdict — and stitches it into a single first-person
confession, validating every fragment and normalizing whitespace
before writing the file.
