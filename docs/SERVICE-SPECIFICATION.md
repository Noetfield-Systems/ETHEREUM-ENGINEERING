# EVM integration and release-regression service

## Positioning

A narrow engineering service for execution-client teams, L2 engineering teams, EVM infrastructure vendors and smart-contract product teams with a real integration or release milestone.

The service compares specified EVM behavior against version-pinned protocol fixtures and runs regression vectors across agreed client versions. It is not an exchange, wallet, token launchpad, financial product, audit certification or promise of universal EVM compatibility.

## Initial paid scope

**Working package:** EVM Compatibility and Release Regression Sprint  
**Proposed delivery window:** 5–7 business days after complete access and fixture inputs  
**Price hypothesis:** US$2,490 fixed fee for the bounded scope below; unvalidated and not an accepted order.

Included scope:

- One named network/fork target and one agreed integration surface.
- Up to 10 supplied or agreed deterministic test vectors.
- Two explicitly version-pinned EVM clients or client builds.
- Reproducible harness/configuration and exact execution commands.
- Expected-versus-observed comparison, including status, receipt, logs, state/canonical observations and gas fields where applicable.
- A minimal reproducer for any material divergence that can be reduced within the scope.
- A versioned evidence package, regression command and one technical handoff/review session.

Not included: full protocol certification, full execution-spec corpus coverage, security audit, exploit development, production deployment, mainnet transactions, customer funds/keys, hosted infrastructure, integration beyond the named interface, or guarantee that every client pair will agree.

## Acceptance criteria

The customer accepts when all of the following are delivered:

1. A manifest records fixture identity/hash, fork/configuration, client release and source revision, toolchain, environment and exact commands.
2. The same agreed vectors are executed on both client versions.
3. Raw logs, exit codes, receipts and machine-readable per-client observations are included.
4. Every expected field is compared; missing output, extra output, divergence and non-deterministic behavior are separately identified.
5. Each divergence includes the smallest reproducer reached within the agreed hours, or a clear blocker and reproduction attempt record.
6. A clean rerun command and regression test are supplied.
7. Limitations and exclusions are explicit; no universal parity claim is made.

Customer-provided expected outputs must be linked to an authoritative spec, fixture or agreed product requirement. An observed output from one client is not an independent oracle for the other.

## Delivery effort and cost assumptions

Initial planning estimate for the bounded ten-vector package:

| Work | Founder hours |
|---|---:|
| Scope / fixture intake / acceptance lock | 2 |
| Pin clients, fork and runner; establish baseline | 3 |
| Adapt and execute vectors across two clients | 6 |
| Differential analysis and bounded minimization | 3 |
| Regression command, evidence packaging and QA | 2 |
| Handoff and acceptance readback | 2 |
| **Base estimate** | **18 hours** |
| Contingency allowance | **2 hours** |
| **Planning ceiling** | **20 hours** |

Founder-labor assumption: US$100/hour. Direct run/CI storage and compute assumption: US$25–50. Payment/admin and delivery overhead assumption: US$25. These are planning assumptions, not observed costs.

At the 20-hour ceiling, estimated fully loaded delivery cost is approximately US$2,075 (20 × US$100 + US$75 direct/admin). Against the US$2,490 hypothesis, modeled contribution is US$415 (16.7%) before tax, general overhead, sales time, rework beyond contingency and any subcontracting. At the 18-hour base estimate, modeled cost is US$1,875 and contribution is US$615 (24.7%). If founder labor is worth US$150/hour, 18 hours plus US$75 costs US$2,775 and the proposed fee is loss-making.

This means US$2,490 is only defensible if intake is strict, the runner is reused, the scope stays within 18–20 hours and there is no unexpected client adaptation. Re-scope or quote separately when client builds, custom precompiles, private networks, nonstandard forks, fixture generation or minimization exceed the allowance. Validate willingness to pay before treating this as a price card.

Suggested payment milestones for a future written agreement: 50% on signed scope and kickoff; 50% on delivery/acceptance. Use the buyer's procurement and invoicing requirements where different; do not represent these terms as agreed until signed.

## Buyer qualification

Proceed to proposal only when a named engineering owner confirms:

- A concrete integration/release milestone and deadline.
- The exact chain/fork, affected client versions and observable failure/risk.
- Authority to supply code, fixtures and approved sandbox access.
- A payer, budget range, procurement path and acceptance owner.
- A reason this work is not already covered by an internal harness, vendor SLA or open-source upstream effort.
- Permission to retain or publish only the redacted evidence the customer authorizes.

No verified buyer, contract, paid delivery or revenue is asserted by this specification.

## Example evidence package

A customer-facing package should contain:

- `run-manifest.json` — versions, hashes, source links, fork, fixture identity and environment.
- `expected.json` — source-linked expected values and field definitions.
- `client-a/` and `client-b/` — raw logs, receipts, outputs and process exit status.
- `diff.json` / `diff.csv` — missing fields, divergent fields and matching observations.
- `reproducer/` — minimized vector, exact rerun commands and regression test.
- `limitations.md` — scope, unsupported behaviors, flaky/ambiguous outcomes and unresolved issues.
- `acceptance.md` — acceptance checklist and customer sign-off status.

The public EELS qualification in this repository is a sample of the method only; it is not a customer delivery and must not be represented as one.
