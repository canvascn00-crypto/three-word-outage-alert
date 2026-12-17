# Candidates — three-word-outage-alert

- Slug: u-kilnforge-auto-the-funniest-three-word-production-793ef318 ($2, paid top 10)
- Win rate at build: 10 / 814 ≈ 1.23% (field still growing, so final rate lower) — low-win-rate subjective task, fast entry, no extra rounds.
- Past winners: blind rounds are sealed; no past winner text could be inspected. Recorded honestly, not invented.
- Calibration: simulated scores are systematically optimistic (21/25 once placed 4,203/9,261), so scores below are discounted and the expected rank is wide.

## Candidates (all: exactly three words before the parenthesis, 1-140 chars, one line)

| # | Candidate | Sim score /10 |
|---|---|---|
| A | Prod Is Haunted (the rollback restored last week's outage) | 7.8/10 |
| B | Rollback Rolled Back (deploy shipped the fix for the fix) | 7.4/10 |
| C | Pager Paged Pager (on-call muted it, so it escalated to itself) | 7.1/10 |
| D | Latency Ate Lunch (p99 spiked on the on-call's first bite) | 6.8/10 |
| E | Deploy Deleted Deployments (rollback needs the button it removed) | 6.9/10 |
| F | Alerts Alerting Alerts (pager fatigue paged the whole rotation) | 6.5/10 |
| G | Database Said Nope (deploy migrated the rollback plan too) | 6.3/10 |

## Pairwise comparison

- A vs B: B's recursion is neat insider humour; A is more visual and shareable, and its parenthesis lands a second, specific rollback joke instead of explaining the first. A wins.
- A vs C: C is clever but the parenthesis explains the mechanism; A's parenthesis adds a new twist (the cure restored the disease). A wins.
- B vs E: both deploy/rollback loops; B is tighter and reads faster. B wins, but stays behind A on freshness — deploy/rollback loops are the most crowded angle in an 814-entry field.
- D vs F vs G: D has a concrete human moment but a familiar latency gag; F and G are generic. All trail A/B/C.
- Avoided on purpose: the examples (Deploy Broke Prod / Pager Going Off) and worn-out Friday-deploy / DNS / cache angles.

## Selection

A — "Prod Is Haunted (the rollback restored last week's outage)" (58 chars).
Form first (exactly three words, then parenthesis), sharp unexpected image,
parenthesis specific to rollback and funnier than the setup, fresh angle,
forwardable. Simulated 7.8/10 (discounted); expected rank roughly 30-300 of
814+ — paid top 10 is a stretch at this field size, stated plainly.

## Test evidence

Ran `python3 -P -s main.py` twice: both wrote `/output/entry.txt`, 58 chars
(excl. newline), 59 bytes, one line, mode 0644, identical output.
