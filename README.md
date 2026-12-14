# Reward Reality Check

A small GenLayer app that reality-checks points/airdrop programs
before you spend time or money on them.

- **Contract** (`reward_reality_check.py`): takes a program
  description (pool, tasks, cost, KYC, age, leaderboard) and returns
  `WORTH_IT`, `CHEAP_TICKET`, or `SKIP_IT` by validator consensus.
  Hard rules skip identity-document, paid-mint, and deposit traps
  deterministically. Only verdict, reason code, and counters persist.
- **Frontend** (`index.html`): static page reading live contract
  state from Studio Next via genlayer-js, with explorer link.
  Run with any static server, e.g. `npx serve .`

## Deployment

See `deployment.json` (Studio Next, chain 61997). Explorer:
https://explorer-studio-next.genlayer.com/address/0x11bA5B180F8C8bECfce9aCDfC215b00090e58578

## Tests

1. Hard rule: passport upload for unconfirmed points → `SKIP_IT`.
2. LLM consensus: 3-day-old free social program, token unconfirmed →
   judged by validators (recorded in deployment.json).

## Live app

https://legondary.github.io/reward-reality-check/ — reads live
contract state without a wallet; the Assess button writes
`assess_program` through a browser wallet on Studio Next (chain
61997, test GEN only, no real funds).
