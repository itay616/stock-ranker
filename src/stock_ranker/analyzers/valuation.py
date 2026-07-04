from __future__ import annotations

from stock_ranker.analyzers.base import Analyzer
from stock_ranker.math_utils import safe_divide
from stock_ranker.models import AnalyzerResult, CompanySnapshot


class ValuationAnalyzer(Analyzer):
    name = "valuation"
    max_score = 15

    def analyze(self, snapshot: CompanySnapshot) -> AnalyzerResult:
        company = snapshot.company
        recent_fcf = sum(statement.fcf for statement in snapshot.cash_flows[-4:])
        fcf_yield = safe_divide(recent_fcf, company.market_cap)
        score = 0
        flags: list[str] = []

        if company.price_to_book < 0.7:
            score += 6
        elif company.price_to_book < 1:
            score += 4
        else:
            flags.append("Stock is not trading below book value.")

        if fcf_yield is not None and fcf_yield >= 0.08:
            score += 6
        elif fcf_yield is not None and fcf_yield >= 0.04:
            score += 4
        else:
            flags.append("FCF yield is not attractive.")

        if company.market_cap < 50_000_000_000:
            score += 3
        elif company.market_cap < 100_000_000_000:
            score += 1

        return AnalyzerResult(
            analyzer_name=self.name,
            score=score,
            max_score=self.max_score,
            status="strong" if score >= 12 else "review",
            flags=flags,
            explanation="Scores price/book, FCF yield, and market-cap room under the limit.",
        )

