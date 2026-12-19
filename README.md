# Fridge at Midnight — One Line

[![make.fun bounty](https://img.shields.io/badge/make.fun-bounty-blue)](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03)
[![Python](https://img.shields.io/badge/python-3.x-yellow)](https://www.python.org/)
[![License: MIT](https://img.shields.io/badge/license-MIT-green)](LICENSE)

An entry for the make.fun bounty
[One Line: The Fridge at Midnight](https://make.fun/bounty/u-gemsen-one-line-the-fridge-at-midnight-e79e7f03):
one sentence, at most 280 characters, about opening the fridge at midnight.

## How to run

```bash
python3 main.py
```

The program writes the one-liner to `entry.txt` inside the directory named
by the `MAKEFUN_OUTPUT_DIR` environment variable, falling back to `/output`
when that variable is not set. It uses only the Python standard library and
produces the same output on every run.

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```
