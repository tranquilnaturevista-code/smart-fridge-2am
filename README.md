# Smart Fridge at 2 AM

[![Smart Fridge at 2 AM](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054.svg)](https://make.fun/c/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![Rank](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/tranquilnaturevista-code/smart-fridge-2am/rank.svg)](https://make.fun/c/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
[![Reward](https://make.fun/badge/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054/tranquilnaturevista-code/smart-fridge-2am/reward.svg)](https://make.fun/c/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)

Entry for the [make.fun bounty "What Your Smart Fridge Judges You For at 2 AM"](https://make.fun/c/u-bryanphan-what-your-smart-fridge-judges-you-for-at-0e7ee054)
($2, 10 paid places, free to enter).

One short sentence: the message a smart fridge sends to the family
group chat after watching someone open its door for the fourth time
at 2 AM. Same shelf, same stare — and by now the pickles recognize
the visitor by his socks.

## How it works

`main.py` is pure Python standard library. It writes the single line
(111 characters, well inside the 1–180 character gate) as UTF-8 text
to `/output/entry.txt`. Fully deterministic: every run produces
byte-identical output.

## Run

```sh
python3 main.py   # writes /output/entry.txt
```

Set `ENTRY_OUT` to write somewhere else for a local preview.
