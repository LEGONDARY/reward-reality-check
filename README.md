# Reward Reality Check

A small GenLayer app that reality-checks points/airdrop programs
before you spend time or money on them.

- **Contract** (`reward_reality_check.py`): takes a program
  description (pool, tasks, cost, KYC, age, leaderboard) and returns
  `WORTH_IT`, `CHEAP_TICKET`, or `SKIP_IT` by validator consensus.
  Hard rules skip identity-document, paid-mint, and deposit traps
  deterministically only when stated affirmatively; negated or
  ambiguous mentions ("You do not need to upload your passport")
  go to semantic validator consensus instead of a hard skip.
  Only verdict, reason code, and counters persist.
- **Frontend** (`index.html`): static page reading live contract
  state from Studio Next via genlayer-js, with explorer link.
  Run with any static server, e.g. `npx serve .`

## Deployment

See `deployment.json` (Studio Next, chain 61997). Explorer:
https://explorer-studio-next.genlayer.com/address/0x24a05f6b8B16eB6614F5Eb36B245FDB5FE90b9E8

## Tests

1. Negated trap: new free program, officially confirmed reward,
   "You do not need to upload your passport" → `WORTH_IT` by LLM
   consensus (no hard skip).
2. Hard rule: affirmative passport upload for unconfirmed points →
   `SKIP_IT`.
3. Local negation routing: `python3 test_negation.py`.

## Live app

https://legondary.github.io/reward-reality-check/ — reads live
contract state without a wallet; the Assess button writes
`assess_program` through a browser wallet on Studio Next (chain
61997, test GEN only, no real funds).
