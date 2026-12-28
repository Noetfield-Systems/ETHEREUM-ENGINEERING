# Ethereum Engineering

EVM execution. Contract invariants. L2 integration.

Independent public specialist engineering repository. Market-first, evidence-backed, reusable engineering. No live financial action, certification, partnership or research breakthrough is claimed.

## Run

```sh
python -m unittest discover -s tests -v
python engine.py fixtures/example.json
python -m http.server 8000 --directory public
```

The initial instrument operates on explicit local fixtures; it is not a production service. See [foundation](docs/FOUNDATION.md), [whitepaper](docs/WHITEPAPER.md), [execution](docs/EXECUTION.md), [registry](registry/sources.json). Public site: `public/index.html`. CI builds a downloadable static release artifact. No automatic customer data collection.

## Official cross-client qualification

- [Reproducible official EELS/Hive cross-client procedure](docs/CROSS-CLIENT-QUALIFICATION.md)
- [One-command Geth/Reth fixture run](scripts/run_official_cross_client.sh)
- [Pinned Hive client and simulator matrix](fixtures/official-reorg-hive.yaml)
- [Service specification and unit economics](docs/SERVICE-SPECIFICATION.md)
- [Commercial proposal template](docs/COMMERCIAL-PROPOSAL-TEMPLATE.md)
- [Dated lead research](docs/LEAD-RESEARCH-2026-12.md)
- [Outreach drafts — not sent](docs/OUTREACH-DRAFTS.md)

Run the official reorg qualification on Linux with Git, Go 1.24+ and Docker:

```sh
bash scripts/run_official_cross_client.sh
```

The first client run is a bounded qualification against named official fixtures; it is not a declaration of universal client parity.

## V2 specialist capability

- [Market and system design](docs/MARKET-AND-SYSTEM-V2.md)
- [Delivery contract](docs/DELIVERY-CONTRACT.md)
- [Benchmark registry](registry/benchmarks.json)
- [Verified native evidence](registry/evidence.json)
- `python workbench.py fixtures/workbench.json`
