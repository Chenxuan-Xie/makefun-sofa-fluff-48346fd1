# Sofa Fluff Denial: Pairwise Image Judge

[![make.fun · u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)
[![rank](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/Chenxuan-Xie/makefun-sofa-fluff-48346fd1/rank.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)
[![reward](https://make.fun/badge/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1/Chenxuan-Xie/makefun-sofa-fluff-48346fd1/reward.svg)](https://make.fun/bounty/u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1?utm_source=github&utm_medium=readme&utm_campaign=u-bryanphan-sofa-fluff-denial-pairwise-image-judge-48346fd1)

![A golden retriever sitting proudly amid exploded sofa cushion fluff, captioned "I HAVE NEVER SEEN THAT CUSHION."](entry.png)

An original editorial cartoon for this bounty: the retriever sits
upright and proud in the middle of the wreckage — chest out, chin up,
eyes sliding sideways — with a tuft of stuffing on its head and another
on its nose, the torn teal cushion slumped open behind it, fluff drifts
across the floor and a trail of paw prints leading straight to the dog.
The caption delivers the denial: "I HAVE NEVER SEEN THAT CUSHION."

The picture was generated from that brief, then converted to a
1024x1024 palette PNG (256 colours, Floyd-Steinberg dithering,
515,602 bytes) to sit comfortably inside the 1 MiB gate. `main.py`
checks the PNG signature, dimensions and size, then copies the
committed `entry.png` to the output directory.

## Run

```sh
python3 -P -s main.py   # writes /output/entry.png
```

Locally, `MAKEFUN_OUTPUT_DIR` overrides the output directory.
