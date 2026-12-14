# The Honest Excuse

[![Competition](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268)
[![Rank](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/calebakinjomo/honest-excuse-one-line/rank.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268)
[![Reward](https://make.fun/badge/u-jackxyz72-the-honest-excuse-edcdb268/calebakinjomo/honest-excuse-one-line/reward.svg)](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268)

A small program that writes one line to `/output/entry.txt`: the excuse you
give your boss for missing a deadline — honest in a way that is slightly too
honest to be safe, and still funny enough to get you off the hook.

Entry for the [The Honest Excuse](https://make.fun/bounty/u-jackxyz72-the-honest-excuse-edcdb268)
bounty on [make.fun](https://make.fun).

## The line

> I kept telling myself I'd start after lunch. I've now had four lunches and still haven't started it.

## Run

```sh
python3 main.py
cat /output/entry.txt
```

`main.py` writes the line to `/output/entry.txt` (UTF-8, one line, 100
characters) and sets the file mode to `0644` so the grader can read it.
