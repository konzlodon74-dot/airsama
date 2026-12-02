[![make.fun](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a)
[![rank](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a/konzlodon74-dot/airsama/rank.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a)
[![reward](https://make.fun/badge/u-coral-stork-91-apakah-semua-air-sama-09b3382a/konzlodon74-dot/airsama/reward.svg)](https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a)

Bounty: https://make.fun/bounty/u-coral-stork-91-apakah-semua-air-sama-09b3382a

## How it works

`main.py` holds a single one-line answer to "Apakah semua air sama?" in a `LINE` constant. The program validates that the line is a single line with no newline characters, between 1 and 140 characters long, not only whitespace, and encodable as UTF-8, exiting with a message if any check fails. When valid, it creates the `/output` directory, writes the line to `/output/entry.txt` as UTF-8 with no trailing newline, and prints the character count.

## Run

```bash
python3 main.py
```
