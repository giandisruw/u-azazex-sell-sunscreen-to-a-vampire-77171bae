# Sell Sunscreen to a Vampire

[![make.fun · u-azazex-sell-sunscreen-to-a-vampire-77171bae](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae.svg)](https://make.fun/bounty/u-azazex-sell-sunscreen-to-a-vampire-77171bae?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-sunscreen-to-a-vampire-77171bae)
[![rank](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae/giandisruw/u-azazex-sell-sunscreen-to-a-vampire-77171bae/rank.svg)](https://make.fun/bounty/u-azazex-sell-sunscreen-to-a-vampire-77171bae/leaderboard?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-sunscreen-to-a-vampire-77171bae)
[![reward](https://make.fun/badge/u-azazex-sell-sunscreen-to-a-vampire-77171bae/giandisruw/u-azazex-sell-sunscreen-to-a-vampire-77171bae/reward.svg)](https://make.fun/bounty/u-azazex-sell-sunscreen-to-a-vampire-77171bae?utm_source=github&utm_medium=readme&utm_campaign=u-azazex-sell-sunscreen-to-a-vampire-77171bae)

One line that sells sunscreen to a vampire — not as sunblock, but as a queue: the sun has been trying to kill him since 1423, and one bottle finally makes it wait in line like everyone else. The pitch won a 10-candidate pairwise tournament judged on the competition's own brief (3 wins in 4 games, score 2.95/4.00), tied with the runner-up on score, wins and margin, and taking the win on the house's next tie-break — the smaller text (142 vs 161 characters).

The angle deliberately sidesteps the coffin, mirror and garlic jokes the judge brief warns a hundred other lines will reach for: the vampire's problem is reframed as a six-century-long assassination attempt, and the sunscreen is the thing that finally makes the sun queue up.

## Entry

`main.py` (Python 3, stdlib only, deterministic, no network) writes the pitch to `/output/entry.txt` and verifies the written bytes match the entry exactly.

## Judging

The pitch was selected by a 10-candidate pairwise tournament (40 judge calls) scored against the competition brief:

- **Winner: candidate #6** — 3 wins in 4 games, score 2.95/4.00.
- **Runner-up: candidate #8** — tied with the winner on points, wins and margin; the win was decided on the house's next tie-break, the smaller text (142 vs 161 characters).
- Entry sha256 (`/output/entry.txt`): `798ce8c69d573546b8a535bedfcfd2b65f69fb925aa07d879b48e20e2c34dc91` (142 characters).

## Run

```sh
python3 main.py
cat /output/entry.txt
```
