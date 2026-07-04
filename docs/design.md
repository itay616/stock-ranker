# Stock Ranker Design

The project has two main stages.

```text
All chip companies
  -> hard screening
  -> analyzers
  -> score + red flags
  -> ranked list
```

## Hard Screening

Hard screening is the entrance gate. A company either passes or fails.

Current hard-screen rules:

- Chip or semiconductor-related company
- Listed in the US or Asia
- Market cap below $100B
- Positive credit rating
- Dividend yield above 2%
- At least 20 years of dividends
- Debt/assets no more than 50%
- Price/book below 1
- Current assets at least twice current liabilities
- Long-term debt below working capital
- CFO positive in most recent quarters
- FCF positive in most recent quarters
- EPS positive in the available history

Companies that fail hard screening are excluded from the ranked list.

## Analyzers

Analyzers score companies that pass hard screening. Each analyzer returns:

- score
- max score
- status
- explanation
- red flags
- confidence

Current analyzers:

| Analyzer | Type | Checks |
| --- | --- | --- |
| Cash Flow | Code | CFO consistency, FCF consistency, CFO growth, CFO/net income, volatility |
| Dividend | Code | Dividend history, yield, FCF coverage |
| Balance Sheet | Code | Liquidity, debt, working capital, goodwill/intangibles |
| Working Capital | Code | DSO, DIO, DPO, working capital direction |
| Valuation | Code | Price/book, FCF yield, market cap room |
| Growth | Code | Revenue growth, operating income growth, R&D intensity |
| DuPont | Code | ROE decomposition into profitability, efficiency, and leverage |

Planned analyzers:

| Analyzer | Type | Checks |
| --- | --- | --- |
| Accounting Quality | AI | Revenue recognition, depreciation assumptions, doubtful debt provisions |
| Off-Balance-Sheet | AI | Guarantees, pension obligations, hedging, purchase commitments |
| Customer Diversification | Mixed | Customer concentration and sector dependency |
| Acquisition Quality | Mixed | Acquisition frequency, goodwill growth, organic vs acquired growth |
| Insider Activity | Mostly code | Insider selling, buying, and owner alignment |
| Competitive Advantage | Mixed | Scale, brand, switching costs, R&D moat |
| News Monitor | Mixed | Fetch announcements and classify importance |

## Code vs AI

Use code for formulas and numeric checks.

Use AI for report text, accounting notes, and announcements.

AI should return structured findings. Code should decide how those findings affect scores.

## First MVP Boundary

The first working version uses sample data and in-memory ranking. It does not yet connect to real financial APIs or a database.

Next steps:

1. Add real data ingestion.
2. Store raw and normalized financial data.
3. Add AI filing review.
4. Add a dashboard.
5. Add quarterly and 20-minute background jobs.
