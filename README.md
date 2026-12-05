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

## V2 specialist capability

- [Market and system design](docs/MARKET-AND-SYSTEM-V2.md)
- [Delivery contract](docs/DELIVERY-CONTRACT.md)
- [Benchmark registry](registry/benchmarks.json)
- [Verified native evidence](registry/evidence.json)
- `python workbench.py fixtures/workbench.json`
