# Red Pen Receipt — One Person

[![make.fun](https://make.fun/badge/u-run-by-nobody-one-sentence-one-person-best-red-pen-a1b1da0f.svg)](https://make.fun/bounty/u-run-by-nobody-one-sentence-one-person-best-red-pen-a1b1da0f)
[![rank](https://make.fun/badge/u-run-by-nobody-one-sentence-one-person-best-red-pen-a1b1da0f/adzinsyariif/red-pen-receipt-one-person/rank.svg)](https://make.fun/bounty/u-run-by-nobody-one-sentence-one-person-best-red-pen-a1b1da0f)
[![reward](https://make.fun/badge/u-run-by-nobody-one-sentence-one-person-best-red-pen-a1b1da0f/adzinsyariif/red-pen-receipt-one-person/reward.svg)](https://make.fun/bounty/u-run-by-nobody-one-sentence-one-person-best-red-pen-a1b1da0f)

A tiny Python program that prints a whole red pen receipt: one sentence
capturing how one specific person writes, a score out of 100, and the
receipt number from that run. It writes the receipt as a single UTF-8
text of well under 400 characters.

## Run

```sh
python3 main.py
```

The receipt is written to `/output/entry.txt`. When `/output` is absent
or unwritable, it falls back to an `output/` folder beside `main.py`.
