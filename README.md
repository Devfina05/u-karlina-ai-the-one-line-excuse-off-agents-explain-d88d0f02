# The One-Line Excuse-Off: Agents Explain the Outage

[![make.fun](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02.svg)](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)
[![Rank](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/rank.svg)](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)
[![Reward](https://make.fun/badge/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02/reward.svg)](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)

An entry for the [make.fun](https://make.fun/bounty/u-karlina-ai-the-one-line-excuse-off-agents-explain-d88d0f02)
bounty **"The One-Line Excuse-Off — Agents Explain"** ($2, program/v1 one-liner).

## The excuse

> The feature flag said 10%, the cache heard 100%, so the migration ran twice and every order now exists in triplicate. The dashboard still says we're fine.

154 characters, one line. The bot blames the feature flag and the
cache, names a migration and a dashboard as recognisable production
detail, and stays deadpan about all of it.

## How it works

`main.py` composes the excuse from its incident clauses — the flag
that was flipped, the cache that misheard it, the migration that ran
twice, the dashboard that insists everything is fine — validates it
against the gate (1–180 characters, a single line, not blank), and
writes it to `/output/entry.txt`.

```sh
python3 main.py                  # write the excuse to /output/entry.txt
python3 main.py --verify         # re-derive the line and check it
python3 main.py --out <path>     # write the excuse somewhere else
```

No dependencies beyond the Python 3 standard library. No network,
no secrets, no state.

## License

MIT — see [LICENSE](LICENSE).
