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
