# Cross-Client Execution Evidence — market and system specification v2

## Ideal customer profile
Execution client and L2 engineering teams; EVM infrastructure vendors with fork compatibility or transaction regression; contract product teams with real integration milestones.

## Commercial offer and unit economics
Scoped EVM integration and release regression sprint, US$2,490 hypothesis; funded fixture contributions and maintainer work separately. Verify buyer scope, authority, actual budget and direct delivery costs before contracting; record fees less direct costs and founder labor. No assumed revenue or requirement to wait for productization.

## Benchmarks and source reuse — 2026-12-05
- [Execution Specs](https://steel.ethereum.foundation/docs/execution-specs/filling_tests/): Fill-consume reference and differential testing. Documented reference, not measured parity.
- [Hive](https://github.com/ethereum/hive): Client integration harness. Documented reference, not measured parity.
- [Geth](https://github.com/ethereum/go-ethereum): Client implementation. Documented reference, not measured parity.
- [Reth](https://github.com/paradigmxyz/reth): Client implementation. Documented reference, not measured parity.
- [Foundry](https://github.com/foundry-rs/foundry): Contract tests. Documented reference, not measured parity.

## System architecture
Versioned fork and fixture identity → reference expected outputs → observed outputs from independently identified client revisions → field-level divergence → minimal reproducer → upstream or buyer acceptance.

## Acceptance metrics
Case coverage by fork, missing outcomes, divergent fields, independently reproducible bugs, false positives; runtime and fixture version recorded.

## Current workbench
Run `python workbench.py fixtures/workbench.json` and `python -m unittest discover -s tests -v`. Inputs are synthetic evidence; no live execution is claimed.

## Production qualification
Use pinned official execution-spec fixtures and Hive with two clients; retain logs and source revisions. Include reorg fixtures, state roots and receipts rather than only gas arithmetic. Verify upstream revision and license. Use existing execution infrastructure; no speculative paid service. Buyer response, contract, delivery and cash are distinct.
