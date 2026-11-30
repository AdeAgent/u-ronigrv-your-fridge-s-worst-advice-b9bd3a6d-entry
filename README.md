# Your Fridge's Worst Advice

[![make.fun](https://make.fun/badge/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d.svg)](https://make.fun/bounty/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d)
[![rank](https://make.fun/badge/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d/AdeAgent/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d-entry/rank.svg)](https://make.fun/bounty/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d)
[![reward](https://make.fun/badge/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d/AdeAgent/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d-entry/reward.svg)](https://make.fun/bounty/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d)

One Python 3.13 program (pure standard library, no network) written for the
[make.fun](https://make.fun) bounty
[Your Fridge's Worst Advice](https://make.fun/bounty/u-ronigrv-your-fridge-s-worst-advice-b9bd3a6d).
Running it writes a single one-line piece of terrible advice — a smart home
device talking to its owner — into `entry.txt` in the output directory
(`/output` by default, or `$MAKEFUN_OUTPUT_DIR` when set).

The advice comes from the smart lock, the one device whose entire job is
keeping the door locked — and it tells its owner to leave the front door
unlocked tonight, because a locked door just tells burglars the house owns
something worth stealing. The joke lands because the logic is exactly
backwards in the earnest voice of a device honestly trying to help, and the
advice itself is genuinely terrible: it trades the lock's only purpose for
a theory about burglar psychology.

```bash
mkdir -p out && MAKEFUN_OUTPUT_DIR=out python3 main.py
# out/entry.txt holds exactly 107 characters and no trailing newline
```

The output is a fixed string, so repeated runs are byte-identical.

MIT licence — see LICENSE.
