# Proposal — EVM integration and release-regression sprint

**Prepared for:** [Customer legal name]  
**Prepared by:** Noetfield Systems — Ethereum Engineering  
**Proposal date:** [Date]  
**Expiry:** [Date]  
**Customer owner:** [Engineering decision owner]  
**Delivery owner:** [Name / role]

> This is a proposal template, not an executed agreement, accepted purchase order, or guarantee of compatibility. Final terms are subject to an agreed statement of work and applicable customer procurement requirements.

## 1. Objective

Provide a reproducible, bounded regression assessment for one named EVM integration or release milestone. The work compares agreed deterministic vectors against two version-pinned execution clients and identifies observable differences against source-linked expected outcomes.

The engagement is engineering evidence and regression support. It is not an audit certification, complete protocol-conformance opinion, financial product, custody service, or guarantee of universal client parity.

## 2. Proposed scope

**Network / fork:** [Network and fork]  
**Integration surface:** [Engine API / JSON-RPC / transaction / contract interface]  
**Client A:** [Client, exact release and revision]  
**Client B:** [Client, exact release and revision]  
**Fixture source:** [Official specification / fixture release / customer acceptance source]  
**Vectors:** Up to 10 deterministic vectors  
**Target milestone:** [Release / integration milestone and target date]

Included:

- Intake and pinning of the agreed source, fork configuration, fixture identities and client revisions.
- Reproducible execution of the same agreed vectors on both clients.
- Capture of commands, environment metadata, exit codes, logs, receipts and relevant state observations.
- Field-level expected/actual comparison, including missing fields, extra fields, divergences and allowed alternative outcomes.
- Bounded minimization of material divergences within the included engineering allowance.
- A regression command, machine-readable evidence package and one technical handoff.

## 3. Deliverables

1. **Run manifest:** fixture identity and hashes, fork/configuration, exact client and tool versions, environment and commands.
2. **Execution records:** raw per-client logs, exit status, receipts and relevant state observations.
3. **Differential report:** per-vector results, expected versus actual fields, missing outputs and unresolved differences.
4. **Reproducer:** minimized vector and automated regression test where a material divergence can be isolated within scope.
5. **Handoff note:** limitations, assumptions, unresolved items and rerun instructions.

Expected outcomes must come from an authoritative specification, official fixture, or written customer requirement. One client's observed output will not be treated as the oracle for another.

## 4. Schedule

Estimated delivery: **5–7 business days** after all required inputs, access and the acceptance criteria are confirmed.

The schedule assumes the agreed clients can be run in the supplied or standard isolated environment. Client source builds, custom forks, nonstandard genesis/state preparation, private infrastructure or unavailable fixture tooling may require a revised schedule and price.

## 5. Acceptance

The delivery is ready for acceptance when:

- The manifest identifies each fixture, source and client revision.
- The same agreed vectors have been attempted against both clients.
- Raw logs and structured outputs are included for each attempted run.
- Each expected field is classified as matching, divergent, missing, extra, allowed alternative, or not observed.
- Any material divergence is accompanied by a minimal reproducer where feasible, or by a documented blocker and reproduction attempt.
- The clean rerun command and limitations are supplied.

An execution failure, skipped test, timeout, missing result or uncollected output will be reported as such and will not be counted as a pass. Acceptance does not imply full EVM compliance, production certification or absence of defects outside the agreed test scope.

**Customer acceptance owner:** [Name / title]  
**Acceptance response due:** [Date]  
**Acceptance record:** [Written approval / ticket / procurement system]

## 6. Fees and payment hypothesis

**Proposed fixed fee: US$2,490**, subject to final intake and scope approval.

Proposed milestones, unless customer procurement requires otherwise:

- 50% at signed scope and kickoff.
- 50% on delivery of the agreed evidence package.

This price is a market hypothesis, not a previously accepted price, contract, invoice or revenue. Additional vectors, extra clients, custom source builds, expanded minimization, production support or scope changes require written approval and a separate estimate.

Applicable taxes, currency conversion, payment terms, and invoicing requirements will be set out in the final agreement.

## 7. Customer responsibilities

The customer provides:

- A named engineering owner and acceptance owner.
- The release/integration milestone, exact scope and success criteria.
- Permission to test the supplied code, binaries, fixtures and interfaces.
- Non-secret deterministic inputs and approved sandbox access where needed.
- Written confirmation of any handling, retention or publication restrictions.

No mainnet transactions, customer keys, wallet operations, customer funds or production financial actions are included.

## 8. Security, confidentiality and publication

Customer-specific materials will be handled only through an agreed, authorized channel and environment. No confidential customer inputs will be placed in public issues or repositories. Public case studies, source contributions or disclosure of findings require explicit written authorization. Public open-source fixture references may be cited where appropriate without exposing customer material.

## 9. Exclusions and change control

Excluded unless separately agreed:

- Full execution-spec corpus or complete client certification.
- Security audit or formal verification of a complete application.
- Exploit development or offensive testing.
- Production deployment, on-call, SLA or 24/7 support.
- Hosted infrastructure or paid third-party services.
- Mainnet transactions, signing, custody or customer financial operations.
- Client defects or fixes outside the agreed reproduction and reporting scope.

Any scope change must document the additional work, fee, schedule and revised acceptance criteria before execution.

## 10. Authorization

This template becomes binding only through a separately executed agreement, statement of work or valid purchase order accepted by both parties.

**For the customer:** [Name / title / signature / date]  
**For Noetfield Systems:** [Name / title / signature / date]
