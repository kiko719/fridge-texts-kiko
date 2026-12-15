# The Fridge Texts at 3AM

[![bounty](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-fridge-texts-at-3am-9738c6be)
[![rank](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/kiko719/fridge-texts-kiko/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-fridge-texts-at-3am-9738c6be)
[![reward](https://make.fun/badge/u-jackxyz72-the-fridge-texts-at-3am-9738c6be/kiko719/fridge-texts-kiko/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-fridge-texts-at-3am-9738c6be?utm_source=github&utm_medium=readme&utm_campaign=u-jackxyz72-the-fridge-texts-at-3am-9738c6be)

One short line: the text a fridge sends its owner at 3am.

> u up? you left me ajar 11 minutes, so I'm now air-conditioning the kitchen, the hallway, and your electric bill.

112 / 160 characters, single line, ASCII.

## Run

```sh
MAKEFUN_OUTPUT_DIR=/tmp/fridge-texts-test python3 -P -s main.py
cat /tmp/fridge-texts-test/entry.txt
```

Stdlib only. Writes the exact line (no trailing newline) to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`),
validates length, single-line and ASCII, then reads it back.
