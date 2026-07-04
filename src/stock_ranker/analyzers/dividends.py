from __future__ import annotations

from stock_ranker.analyzers.base import Analyzer
from stock_ranker.math_utils import safe_divide
from stock_ranker.models import AnalyzerResult, CompanySnapshot


class DividendAnalyzer(Analyzer):
    name = "dividends"
    max_score = 15

    def analyze(self, snapshot: CompanySnapshot) -> AnalyzerResult:
        company = snapshot.company
        recent_cash_flows = snapshot.cash_flows[-4:]
        ttm_fcf = sum(statement.fcf for statement in recent_cash_flows)
        ttm_dividends = abs(sum(statement.dividends_paid for statement in recent_cash_flows))
        coverage = safe_divide(ttm_fcf, ttm_dividends)

        score = 0
        flags: list[str] = []

        if company.dividend_years >= 30:
            score += 5
        elif company.dividend_years >= 20:
            score += 4

        if company.dividend_yield >= 0.03:
            score += 3
        elif company.dividend_yield > 0.02:
            score += 2

        if coverage is not None and coverage >= 2:
            score += 5
        elif coverage is not None and coverage >= 1:
            score += 3
        else:
            flags.append("Dividend is not clearly covered by free cash flow.")

        if all(statement.fcf > abs(statement.dividends_paid) for statement in recent_cash_flows):
            score += 2
        else:
            flags.append("At least one recent quarter did not cover dividends from FCF.")

        return AnalyzerResult(
            analyzer_name=self.name,
            score=score,
            max_score=self.max_score,
            status="strong" if score >= 12 else "review",
            flags=flags,
            explanation="Scores dividend history, yield, and free-cash-flow coverage.",
        )

