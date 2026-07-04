# Stock Ranker

Stock Ranker is an early-stage research engine for semiconductor companies.

The first version has two core layers:

1. **Hard screening**: pass/fail rules that decide whether a company qualifies.
2. **Analyzers**: scoring modules that evaluate the companies that pass.

The project intentionally keeps numeric calculations in deterministic code. AI-assisted review can be added later for filing notes, accounting policies, customer concentration, and off-balance-sheet risks.

## Current MVP

- Sample semiconductor company data
- Hard screening rules
- Analyzer interface
- Cash flow analyzer
- Dividend analyzer
- Balance sheet analyzer
- Working capital analyzer
- Valuation analyzer
- Growth analyzer
- Scoring engine
- Ranking service
- Tests

## Run

```bash
python -m stock_ranker.cli
```

## Test

```bash
python -m pytest
```

