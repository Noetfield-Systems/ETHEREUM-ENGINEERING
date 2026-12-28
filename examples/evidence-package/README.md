# EVM evidence package template

This directory contains blank templates for a future customer or public fixture run. They contain **no observed client outcomes** and are not evidence of a completed execution.

Copy the templates into a uniquely identified run directory and fill every required field from the actual source, fixture, execution environment and raw results. Preserve the source data and logs unmodified. Use explicit `null` or `not_run` for fields that have not been observed; never substitute an output from one client as the independent expected value for another.

Suggested completed package:

- `run-manifest.json`: exact source, fixture, fork, client and environment pins.
- `fixture-observation-<client>.json`: one file per client and fixture, including process status and raw output references.
- `differential-report.json`: field-level expected/actual comparison and classification.
- `logs/`: unmodified logs and receipts.
- `reproducer/`: minimal case and deterministic rerun command, if a divergence is confirmed.
- `limitations.md`: coverage, allowed alternatives, missing evidence and unresolved issues.

The official EELS/Hive experiment documented in [CROSS-CLIENT-QUALIFICATION.md](../../docs/CROSS-CLIENT-QUALIFICATION.md) is a methodology example. A successful run only supports the exact fixtures and client revisions actually executed.
