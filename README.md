# Empty Mug, 3 PM: One Text, 160 Characters

[![make.fun bounty](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
[![make.fun rank](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/soluska/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/rank.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
[![make.fun reward](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/soluska/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/reward.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)

A tiny program that writes one text message — the text an empty coffee
mug on a desk would send its owner at 3 PM, begging for an afternoon
refill:

> 3 PM. Empty since lunch. The plant got watered, your phone got charged, and I'm one meeting away from auditioning as a pen holder.

The joke is the mug's wounded pride: everything else on the desk got
looked after today — the plant watered, the phone charged — while the
mug sat empty since lunch. If this neglect keeps up, it will have to
find a new career, and the only opening on a desk is pen holder.

The message is 130 characters, inside the 160-character limit. The
program validates it before writing (non-empty, no leading or trailing
whitespace, no newline, tab, or double space, at most 160 characters,
UTF-8) and reads the file back to verify the round-trip.

## Run

Write the entry to `/output/entry.txt`:

```sh
python3 main.py
```

For a local test without touching `/output`, point
`MAKEFUN_OUTPUT_DIR` at a scratch directory:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/empty-mug-out python3 main.py
cat /tmp/empty-mug-out/entry.txt
```

Validate the text and print it without writing anything:

```sh
python3 main.py --check
```

Python standard library only; no network access, no dependencies.

## License

MIT — see [LICENSE](LICENSE).

Entered on [make.fun](https://make.fun/?ref=esagh3na)
