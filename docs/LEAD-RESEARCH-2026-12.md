# EVM engineering lead research — 2026-12-28

## Scope and evidence discipline

This is a public-source prospect and ecosystem watchlist, not a qualified pipeline. A release, repository or maintainer activity is a technical relevance signal only. It does not prove a buyer need, budget, procurement authority, willingness to outsource, relationship, or permission to contact. No outreach has been sent.

Prioritize teams with a specific cross-client, fork-activation, transaction/receipt, state-root or release-regression milestone. Prefer an engineering owner who can provide a reproducible issue, approved fixtures and a budgeted acceptance criterion.

## Shortlist

| Organization / project | Dated public signal | Fit hypothesis | Qualification status |
|---|---|---|---|
| Ethereum execution-specs / Ethereum Foundation ecosystem | `tests@v21.0.3` published 2026-11-20 at commit `391d8a05d5cb182542ac7e7330c858b6ee03f990`; release notes describe 416 Engine API reorg fixtures. | Upstream fixture quality, differential coverage and funded public-good engineering; contribution pathway rather than presumed commercial buyer. | Technical relevance confirmed; funding path and buyer scope unverified. |
| Go Ethereum (Geth) | Geth `v1.17.12` published 2026-12-23; release commit `d3ba1c855165511672968a391c4b51dbfc8db3a0`. | Regression evidence around fork upgrades, state transitions, receipts and reorg handling; likely best approached through public reproducible bugs or upstream tests. | Release activity confirmed; no paid need or procurement evidence. |
| Paradigm / Reth | Reth `v2.12.1` published 2026-12-08; annotated tag resolves to commit `749867fecaafa39bdc1b176976df0cee2c8f8f37`. | Differential regression for execution behavior and compatibility as Reth is integrated into infrastructure or rollup stacks. | Release activity confirmed; no paid need or procurement evidence. |
| Nethermind | Nethermind `v2.3.0` published 2026-12-02, target commit `8b187c8ce01590ea60cfae0aa6cc0665bb70c74e`. | Additional client for later expansion of the matrix; possible integration testing around fork/reorg support. | Release activity confirmed; not included in the first two-client experiment. No paid need evidenced. |
| Offchain Labs / Arbitrum Nitro | Nitro `v3.13.0` published 2026-12-08; public repository commit `b72783f5a8cccaf59884d78a1b1c1c0a073fa631` dated 2026-11-16 includes a change titled for Nitro/Reth Stylus self-destructed fragments. | A specific Reth-related execution/integration regression signal makes this a stronger L2 engineering discovery target than generic ecosystem outreach. | Technical relevance signal only; no buyer, scope or budget confirmed. |
| Optimism / op-geth | op-geth `v1.101702.3` published 2026-08-31. | EVM-compatible client integration and release regression across OP Stack client variants. | Older release signal; refresh current activity and identify an actual integration milestone before prioritizing. |

## Primary sources and source dates

- [execution-specs release tests@v21.0.3](https://github.com/ethereum/execution-specs/releases/tag/tests%40v21.0.3) — published 2026-11-20.
- [Geth release v1.17.12](https://github.com/ethereum/go-ethereum/releases/tag/v1.17.12) — published 2026-12-23.
- [Reth release v2.12.1](https://github.com/paradigmxyz/reth/releases/tag/v2.12.1) — published 2026-12-08.
- [Nethermind release 2.3.0](https://github.com/NethermindEth/nethermind/releases/tag/2.3.0) — published 2026-12-02.
- [Arbitrum Nitro release v3.13.0](https://github.com/OffchainLabs/nitro/releases/tag/v3.13.0) — published 2026-12-08.
- [Offchain Labs Nitro repository](https://github.com/OffchainLabs/nitro/commit/b72783f5a8cccaf59884d78a1b1c1c0a073fa631) — commit dated 2026-11-16; message refers to Nitro/Reth Stylus behavior.
- [Optimism op-geth release v1.101702.3](https://github.com/ethereum-optimism/op-geth/releases/tag/v1.101702.3) — published 2026-08-31.
- [Hive orchestration repository and pinned integration harness](https://github.com/ethereum/hive/commit/28abc34dfd2a8199560f0faee3a847a411b88ab4) — commit dated 2026-12-11; records Reth and Nethermind source-build maintenance.

## Next qualification steps

1. Turn each technical signal into a specific public issue, release acceptance need, funded grant/RFP or buyer-authored integration milestone.
2. Record named engineering owner, decision authority, deadline, budget evidence and procurement route separately.
3. Do not scrape personal addresses or send unsolicited messages; use existing authorized relationships and public contribution channels.
4. Keep upstream contributions and grant-funded public goods separate from paid customer integration work.
5. Mark a lead qualified only after a real two-way response establishes scope, authority, budget and an acceptance owner.
