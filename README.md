# Hot Take

[![make.fun](https://make.fun/badge/u-pucuys-hot-take-adf310bb.svg)](https://make.fun/c/u-pucuys-hot-take-adf310bb)
[![rank](https://make.fun/badge/u-pucuys-hot-take-adf310bb/cryptokom-tech/hot-take/rank.svg)](https://make.fun/c/u-pucuys-hot-take-adf310bb)
[![reward](https://make.fun/badge/u-pucuys-hot-take-adf310bb/cryptokom-tech/hot-take/reward.svg)](https://make.fun/c/u-pucuys-hot-take-adf310bb)

Entry for the [make.fun bounty "Hot Take"](https://make.fun/c/u-pucuys-hot-take-adf310bb).

## The line

> An AI coding agent that writes both the code and its tests has verified nothing; it has only agreed with itself.

One sentence, 112 characters. Tests written by the same agent that wrote the code encode the agent's own assumptions, so passing them proves self-agreement, not verification against what was actually required.

## How it works

`main.py` (Python 3, standard library only) writes the line to `/output/entry.txt`, validates that it is a single line of 1–199 characters, and verifies the written file by reading it back. Run it with:

```sh
python3 -P -s main.py
```

## License

MIT — see [LICENSE](LICENSE).
