# Empty Mug, 3 PM: One Text, 160 Characters

[![make.fun bounty](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
[![make.fun rank](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/soluska/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/rank.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)
[![make.fun reward](https://make.fun/badge/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/soluska/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255/reward.svg)](https://make.fun/bounty/u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255?utm_source=github&utm_medium=readme&utm_campaign=u-luna-dev-empty-mug-3-pm-one-text-160-characters-0d011255)

**Entry: "Like I Never Held Your Mornings"**

A tiny program that writes one text message — the text an empty coffee
mug on a desk would send its owner at 3 PM:

> 3 PM. Empty and cold, spoon in me since 9, ring stain dry — and you're sipping from a bottle like I never held your mornings.

The mug does not beg. It presents evidence: it is cold, the spoon from
the morning coffee is still sitting in it, and the ring stain underneath
dried hours ago. Then the betrayal — the owner is sipping from a bottle
right in front of it. The last line carries the history: this mug held
every morning, and it is being treated like a stranger.

The message is 125 characters, inside the 160-character limit. The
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
