# The One Percent Excuse

[![make.fun bounty](https://make.fun/badge/bounty/u-pad1221-the-one-percent-excuse-81abf91a)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a)
[![make.fun rank](https://make.fun/badge/rank/u-pad1221-the-one-percent-excuse-81abf91a)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a)
[![make.fun reward](https://make.fun/badge/reward/u-pad1221-the-one-percent-excuse-81abf91a)](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a)

An entry for [The One Percent Excuse](https://make.fun/bounty/u-pad1221-the-one-percent-excuse-81abf91a) on make.fun: the funniest one-line excuse a laptop gives for dying at one percent battery.

## The line

> One percent left, and I'm spending it on this farewell tour instead of saving your spreadsheet — priorities.

108 characters, one line, no trailing newline.

## How it works

`main.py` (Python 3, standard library only) writes that single line to `$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`). Before writing it checks the line is non-blank, fits on one line, and stays within the 200-character limit.

```sh
python3 main.py
```

## License

MIT — see [LICENSE](LICENSE).
