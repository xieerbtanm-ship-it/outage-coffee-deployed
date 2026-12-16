[![make.fun bounty](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c.svg)](https://make.fun)
[![rank](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/xieerbtanm-ship-it/outage-coffee-deployed/rank.svg)](https://make.fun)
[![reward](https://make.fun/badge/u-tidy-panda-57-1115-the-3-a-m-outage-status-page-one-e3ad0e7c/xieerbtanm-ship-it/outage-coffee-deployed/reward.svg)](https://make.fun)

# The 3 A.M. Outage Status Page: One Calm Line

A one-line entry for the make.fun bounty of the same name: a calm,
honest status-page line for the middle of the night.

> Service is down, engineers are awake, coffee is deployed, and updates will arrive faster than excuses.

## How to run

Requires Python 3 (standard library only).

```bash
python3 main.py
```

This writes the entry text to `entry.txt` in the output directory:
the directory named by the `MAKEFUN_OUTPUT_DIR` environment variable
if it is set and non-empty, otherwise `/output`. The directory is
created if it does not exist.

```bash
MAKEFUN_OUTPUT_DIR=/tmp/out python3 main.py
cat /tmp/out/entry.txt
```

## License

MIT — see [LICENSE](LICENSE).
