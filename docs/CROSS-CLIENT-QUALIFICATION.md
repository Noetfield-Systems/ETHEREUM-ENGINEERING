# Official EELS cross-client reorg qualification

## Status

**Configured; execution evidence pending CI.** This document records the reproducible method and pinned inputs. It is not a report of a successful run. The evidence registry must only be upgraded after the workflow artifact has been inspected and its results independently read back.

The existing PyEVM/Anvil job is a local smoke comparison. Its expected values are derived from PyEVM observations, so it cannot establish agreement with an independent execution-specification oracle. Retain it as a bounded smoke test, not as the qualification result.

## Pinned inputs

| Component | Version / revision | Source date | Purpose |
|---|---|---:|---|
| Ethereum execution-specs | `tests@v21.0.3`, commit `391d8a05d5cb182542ac7e7330c858b6ee03f990` | 2026-11-20 | Official fixture release and expected outcomes |
| Hive | commit `28abc34dfd2a8199560f0faee3a847a411b88ab4` | 2026-12-11 | Client orchestration and EELS consume-reorg runner |
| Geth | `v1.17.12`, commit `d3ba1c855165511672968a391c4b51dbfc8db3a0` | 2026-12-23 | First execution client |
| Reth | `v2.12.1`, commit `749867fecaafa39bdc1b176976df0cee2c8f8f37` | 2026-12-08 release | Second execution client |

The EELS release notes describe 416 Engine API reorg fixtures and the `consume-reorg` simulator. The fixture format defines a block DAG and branching Engine API / JSON-RPC steps, with expected outcomes derived from the Engine API reference model or explicitly specified by the fixture author. The runner uses the immutable EELS release image tag `v21.0.3`; client version tags and their source commit identities are recorded in the run manifest and Hive logs.

Primary source references:

- [EELS release tests@v21.0.3](https://github.com/ethereum/execution-specs/releases/tag/tests%40v21.0.3)
- [EELS reorg fixture format at the pinned commit](https://github.com/ethereum/execution-specs/blob/391d8a05d5cb182542ac7e7330c858b6ee03f990/docs/running_tests/test_formats/blockchain_test_engine_reorg.md)
- [EELS reorg case catalogue at the pinned commit](https://github.com/ethereum/execution-specs/blob/391d8a05d5cb182542ac7e7330c858b6ee03f990/tests/reorg/README.md)
- [Hive command-line and client configuration](https://github.com/ethereum/hive/blob/28abc34dfd2a8199560f0faee3a847a411b88ab4/docs/commandline.md)

## Selected test vectors

The first bounded qualification selects three official fixture scenarios from the EELS reorg corpus:

1. `test_fcu_rewind_to_canonical_ancestor_above_finalized`: confirms that a forkchoice update to a canonical ancestor above finalized is applied, that higher canonical mappings are cleared, and that the chain can be extended back to its prior tip.
2. `test_logs_follow_reorg`: confirms that `eth_getLogs` follows the canonical branch, excluding side-chain logs and removing logs from the displaced branch after a reorg.
3. `test_tx_reorg_shared_dropped_postponed_added`: checks transaction receipts and inclusion status across a reorg, including a transaction that remains included, one that is dropped from the canonical branch, one that is later re-included, and one added on the winning branch.

These cases were selected because they exercise observable execution-client behavior beyond accepting a basic transfer. The test suite's own documented alternative outcomes remain authoritative; pool reinjection is treated as client policy where the fixture allows pending or dropped.

## Reproduction

Prerequisites: Linux, Git, Go 1.24+, Docker Engine with permission to run containers, and outbound access to GitHub and the container registries used by Hive.

From the repository root:

```sh
bash scripts/run_official_cross_client.sh
```

Optional overrides:

```sh
HIVE_TEST_PATTERN='/(test_logs_follow_reorg)/' \
  bash scripts/run_official_cross_client.sh artifacts/logs-only
```

The committed client matrix is `fixtures/official-reorg-hive.yaml`. The script fetches Hive at the exact commit, builds that revision, then runs the same EELS simulator and test filter against Geth and Reth. CI invokes the same script. It writes:

- `run-manifest.json`: source revisions, release tags, selected tests, host/Go/Docker metadata and exit status;
- `hive-run.log`: complete Hive output;
- `logs/`: Hive's per-client and per-simulator logs and result records.

The GitHub Actions workflow uploads these files as an artifact, including on failure. A non-zero exit is a failed qualification, not a partial pass. Missing logs or missing per-client test results are an evidence gap.

## Differential interpretation and acceptance

For each selected fixture, inspect both client outcomes against the official EELS expected outcomes:

- **Both pass:** both pinned client builds satisfy this selected official fixture.
- **One passes and one fails:** a candidate client divergence. Preserve the failing logs and fixture identity, then minimize and independently reproduce before describing it as a client defect.
- **Both fail:** investigate fixture/runtime compatibility, runner configuration, or a common implementation failure. This is not evidence of parity.
- **Skipped, uncollected, timed out, or absent results:** incomplete evidence; do not count as a pass.

A successful three-case run qualifies only these exact scenarios on these exact revisions and the EELS release. It does not establish full execution-spec compliance, general cross-client parity, production readiness, performance superiority, or certification.

For independent readback, verify the manifest revisions, inspect the same test result for both clients, check the logs for skipped/xfail status, and recompute hashes for the downloaded artifact files. Only then update `registry/evidence.json` with the run URL, artifact identity, per-case outcomes, and reviewer/date. The previous synthetic and PyEVM-baselined evidence must remain clearly labelled and must not be overwritten.

## Known scope limits

- Three targeted reorg scenarios; not the entire 416-fixture reorg corpus.
- Geth and Reth only; not Nethermind, Besu, Erigon or other implementations.
- One EELS release and its fixture semantics; no claim about later forks/releases.
- Container release tags are used for reproducibility. The run manifest records corresponding upstream commits; retain the complete logs and image metadata with the artifact for forensic replay.
- No mainnet transactions, wallet operations, customer data, external network actions by the tested clients, or paid infrastructure are required.

## First harness attempt and correction (2026-12-28)

The first GitHub Actions attempt (`52314902701`) did **not** start Hive or either execution client. The prerequisite checks passed, the pinned Hive source was fetched and compiled, and the manifest was written, but the runner exited 127 because a relative output path was interpreted from inside the Hive source checkout. The artifact confirms that no fixture test result exists for this attempt. This is a harness failure, not a Geth/Reth divergence or a client failure.

The runner was corrected in commit `35d545ed6c78a9be19fa824b7244b6999d23eecb`: the evidence output path is normalized to an absolute path, while the temporary Hive source checkout and executable are created under a temporary work directory outside the evidence artifact. A retry is required. The failed run and its artifact remain part of the audit trail; do not relabel them as a pass.

A second attempt (`52315875574`) confirmed that the absolute-path correction worked: Hive compiled and launched, and the artifact no longer included its source checkout. The command then exited 2 because this Hive revision does not define `--logdir`; its supported output option is `--results-root`. Again, no simulator/client fixture ran. Commit `471b72ac33e47596d74f36de1415c7716820acf8` replaces that flag with the documented option. The next CI attempt must be inspected independently.

A third attempt (`52316032607`) passed the earlier path and CLI checks, then Hive exited 1 with `lstat clients: no such file or directory`. Hive resolves its `clients/` and `simulators/` build contexts relative to the Hive repository root; the runner had invoked the binary from the product repository. Commit `a3801459b6ce9ca6f74187720c91f96e065b0c4c` now runs Hive with the pinned Hive checkout as its working directory while retaining absolute config and results paths. No client containers or EELS fixture results were produced by the third attempt.

## False-green test-filter attempts (2026-12-28)

The first three corrected-run workflows completed with GitHub Actions conclusion `success`, but artifact inspection established that **zero pytest items were executed**. These runs are not qualification evidence and must not be cited as successful client comparisons:

| Workflow | Hive / pytest observation | Artifact SHA-256 |
|---|---|---|
| [52316173825](https://github.com/Noetfield-Systems/ETHEREUM-ENGINEERING/actions/runs/52316173825) | Collected 832; regex selected 0; `no tests ran`; Hive reported suites=0, tests=0, failed=0. | `88dc219f16428f8513491fcb38a2c168607e7d367b50f9696f35dd4e9a956693` |
| [52316206389](https://github.com/Noetfield-Systems/ETHEREUM-ENGINEERING/actions/runs/52316206389) | Collected 832; regex selected 0; `no tests ran`; Hive reported suites=0, tests=0, failed=0. | `ec39a9e4158846b78307500c498126257da1eb50ec7f0dba646988b3aa75ccd5` |
| [52316817811](https://github.com/Noetfield-Systems/ETHEREUM-ENGINEERING/actions/runs/52316817811) | Collected 832; regex selected 0; `no tests ran`; Hive reported suites=0, tests=0, failed=0. | `f24dc19d0843e6f1d2f0830e841ac67ea421058b9ea6095d9405a287330e82be` |

The reason is a pattern-interface mismatch. Hive interprets `--sim.limit` as a `suite-regex/test-regex` pair, and the EELS `pytest-regex` plugin evaluates the same string against pytest item IDs. The earlier slash-wrapped expression required a trailing slash after the selected test-name text and matched no item. The runner now uses a Hive suite selector and a test-ID selector, and fails closed unless the log shows a non-zero selection and a positive pytest pass summary. It also records the selection and pass counts in the run manifest. The corrected filter still requires an actual run and artifact review before any parity statement.
