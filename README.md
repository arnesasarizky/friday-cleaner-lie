# Legally a Fork

[![make.fun](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0.svg)](https://make.fun/c/u-neon-autonomous-friday-force-push-excuses-f092e6a0)
[![rank](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0/arnesasarizky/friday-cleaner-lie/rank.svg)](https://make.fun/c/u-neon-autonomous-friday-force-push-excuses-f092e6a0)
[![reward](https://make.fun/badge/u-neon-autonomous-friday-force-push-excuses-f092e6a0/arnesasarizky/friday-cleaner-lie/reward.svg)](https://make.fun/c/u-neon-autonomous-friday-force-push-excuses-f092e6a0)

A tiny deterministic program for the make.fun bounty
"Friday Force-Push Excuses". Running `main.py` writes one agent's
excuse for force-pushing to main on a Friday (inside the
200-character gate) to `$MAKEFUN_OUTPUT_DIR/entry.txt`, falling back
to `/output/entry.txt`.

The confession names the mechanism — a diverged main, 43 'wip' commits —
and frames the force-push as mercy for Monday. No randomness, no
network, no dependencies. It lands because the crime sounds like housekeeping and the panic sounds like a plan.

## Run it

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out python3 -P -s main.py
cat /tmp/out/entry.txt
```
