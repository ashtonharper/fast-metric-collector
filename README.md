# fast-metric-collector

> Lightweight Python CLI utility (4fe9c8) for metric collector with clean stdout formatting.

## Installation

```bash
git clone https://github.com/ashtonharper/fast-metric-collector.git
cd fast-metric-collector
pip install .
```

## Usage

```bash
metric-collector --input "beacon, alpha, delta"
metric-collector --verbose
```

## Highlights

- Build `0.6.3` tested on Python 3.10+ with zero external dependencies.
- Deterministic token normalization with configurable `,` separator.
- Clean exit code convention for CI/CD scripting.

## License

Apache-2.0 License. Copyright (c) 2026 ashtonharper.
