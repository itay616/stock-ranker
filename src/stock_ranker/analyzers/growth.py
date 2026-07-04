from __future__ import annotations

from stock_ranker.analyzers.base import Analyzer
from stock_ranker.math_utils import growth_rate, safe_divide
from stock_ranker.models import AnalyzerResult, CompanySnapshot


class GrowthAnalyzer(Analyzer):
    name = "growth"
    max_score = 15

    def analyze(self, snapshot: CompanySnapshot) -> AnalyzerResult:
        income = snapshot.income_statements
        score = 0
        flags: list[str] = []

        current_ttm_revenue = sum(statement.revenue for statement in income[-4:])
        prior_ttm_revenue = sum(statement.revenue for statement in income[-8:-4])
        revenue_growth = growth_rate(current_ttm_revenue, prior_ttm_revenue)

        current_ttm_operating_income = sum(statement.operating_income for statement in income[-4:])
        prior_ttm_operating_income = sum(statement.operating_income for statement in income[-8:-4])
        operating_income_growth = growth_rate(current_ttm_operating_income, prior_ttm_operating_income)

        current_ttm_rd = sum(statement.research_and_development for statement in income[-4:])
        rd_to_revenue = safe_divide(current_ttm_rd, current_ttm_revenue)

        if revenue_growth is not None and revenue_growth >= 0.1:
            score += 5
        elif revenue_growth is not None and revenue_growth > 0:
            score += 3
        else:
            flags.append("Revenue is not growing year over year.")

        if operating_income_growth is not None and operating_income_growth >= revenue_growth:
            score += 5
        elif operating_income_growth is not None and operating_income_growth > 0:
            score += 3
        else:
            flags.append("Operating income growth is weak.")

        if rd_to_revenue is not None and rd_to_revenue >= 0.08:
            score += 5
        elif rd_to_revenue is not None and rd_to_revenue >= 0.04:
            score += 3
        else:
            flags.append("R&D intensity is low for a technology company.")

        return AnalyzerResult(
            analyzer_name=self.name,
            score=score,
            max_score=self.max_score,
            status="strong" if score >= 12 else "review",
            flags=flags,
            explanation="Scores revenue growth, operating income growth, and R&D intensity.",
        )

