# World's Worst Guard Dog: The Snack Heist

[![bounty](https://make.fun/badge/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a.svg)](https://make.fun/bounty/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a)
[![rank](https://make.fun/badge/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a/ahmed1813544/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a/rank.svg)](https://make.fun/bounty/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a)
[![reward](https://make.fun/badge/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a/ahmed1813544/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a/reward.svg)](https://make.fun/bounty/u-ikancesi-world-s-worst-guard-dog-the-snack-heist-525e4e1a)

A make.fun bounty entry: a program that draws one wordless comedy image.

## The gag

A big golden guard dog stands on its hind legs at the kitchen counter,
paws planted proudly on the worktop, beaming with dopey pride — while the
tiny masked raccoon it was supposed to chase off stands on the counter
right beside it, cheeks stuffed full of stolen snacks, clutching a
frosted donut. A cookie jar, scattered cookies and a box of donuts
complete the heist. The dog's own bone lies ignored on the floor.

## How it works

`main.py` is pure Python 3 standard library — no third-party packages.
It rasterises the whole scene (dog, raccoon, kitchen counter, snacks)
with simple shape primitives and writes a 1024x1024 PNG with its own
tiny PNG encoder (zlib + struct), well under the 1 MiB cap.

## Run it

```sh
python3 -P -s main.py
# writes /output/entry.png
```
