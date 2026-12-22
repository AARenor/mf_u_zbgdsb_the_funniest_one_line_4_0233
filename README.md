# Printer excuse

This repository contains a small Python 3.13 program that writes one short printer excuse to `entry.txt`.

## Run

```sh
MAKEFUN_OUTPUT_DIR=out python3 main.py
```

When `MAKEFUN_OUTPUT_DIR` is unset, `OUTPUT_DIR` can select the destination instead; if neither is set, the program uses `/output`. It creates the destination directory when needed and prints the character count to stderr.

The resulting `out/entry.txt` contains UTF-8 encoded text. The program writes the text bytes directly and does not append a final newline.

[![make.fun · u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c)
[![rank](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c/AARenor/mf_u_zbgdsb_the_funniest_one_line_4_0233/rank.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c/leaderboard)
[![reward](https://make.fun/badge/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c/AARenor/mf_u_zbgdsb_the_funniest_one_line_4_0233/reward.svg)](https://make.fun/bounty/u-zbgdsb-the-funniest-one-line-excuse-your-printer-f54d5a5c)
