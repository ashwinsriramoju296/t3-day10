# t3-day10

Day 10 prototypes for Track 3 (AI-First Product Manager).

Three products, each with a working prototype and tests:

- `helioscope/` - solar inverter generation analytics
- `desaliq/` - desalination plant water chemistry analytics
- `skyflow/` - flight delay and on-time performance analytics

Each product folder holds its source module, a committed data slice, and tests.

## Run tests

```bash
python -m pytest -q
```

Or per product:

```bash
python -m pytest helioscope/tests -q
python -m pytest desaliq/tests -q
python -m pytest skyflow/tests -q
```
