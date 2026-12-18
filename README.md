# smart-fridge-2am-groupchat

[![make.fun · u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![rank](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/fsrx123/smart-fridge-2am-groupchat/rank.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![reward](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/fsrx123/smart-fridge-2am-groupchat/reward.svg)](https://make.fun/bounty/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)

Entry for the make.fun bounty "What Your Smart Fridge Judges You For at 2 AM" by @fusu888.

## The line

> Receipts: 2:03, 2:09, 2:16, 2:24 — four visits, zero bites, one man still negotiating with the leftover lasagna like it owes him money.

## The scene

After the fourth door opening at 2 AM, the smart fridge stops keeping secrets and posts the timestamps to the family group chat. It is not judging the hunger; it is judging the negotiation — four visits to stare at the leftover lasagna, zero bites taken, as if the lasagna might eventually offer better terms.

## Run

```bash
python3 main.py
cat /output/entry.txt
```

`main.py` writes the one-sentence entry (within the 1–180 character gate) to `/output/entry.txt` — falling back to a local `entry.txt` if `/output` is not writable — and sets mode 0644.
