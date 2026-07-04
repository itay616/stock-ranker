from __future__ import annotations

from stock_ranker.analyzers.base import Analyzer
from stock_ranker.math_utils import safe_divide
from stock_ranker.models import AnalyzerResult, CompanySnapshot


class DupontAnalyzer(Analyzer):
    name = "dupont"
    max_score = 10

    def analyze(self, snapshot: CompanySnapshot) -> AnalyzerResult:
        income = snapshot.income_statements[-4:]
        balances = snapshot.balance_sheets[-4:]

        revenue = sum(statement.revenue for statement in income)
        net_income = sum(statement.net_income for statement in income)
        pretax_income = sum(statement.pretax_income for statement in income)
        ebit = sum(statement.ebit for statement in income)
        average_assets = sum(balance.total_assets for balance in balances) / len(balances)
        average_equity = sum(balance.shareholder_equity for balance in balances) / len(balances)

        tax_burden = safe_divide(net_income, pretax_income)
        interest_burden = safe_divide(pretax_income, ebit)
        operating_margin = safe_divide(ebit, revenue)
        asset_turnover = safe_divide(revenue, average_assets)
        equity_multiplier = safe_divide(average_assets, average_equity)
        roe = safe_divide(net_income, average_equity)

        score = 0
        flags: list[str] = []

        if roe is not None and roe >= 0.15:
            score += 2
        elif roe is not None and roe >= 0.08:
            score += 1
        else:
            flags.append("ROE is weak.")

        if operating_margin is not None and operating_margin >= 0.2:
            score += 3
        elif operating_margin is not None and operating_margin >= 0.12:
            score += 2
        else:
            flags.append("Operating margin is weak.")

        if asset_turnover is not None and asset_turnover >= 0.35:
            score += 2
        elif asset_turnover is not None and asset_turnover >= 0.2:
            score += 1
        else:
            flags.append("Asset turnover is low.")

        if equity_multiplier is not None and equity_multiplier <= 2:
            score += 2
        elif equity_multiplier is not None and equity_multiplier <= 3:
            score += 1
        else:
            flags.append("ROE may be heavily supported by leverage.")

        if tax_burden is not None and interest_burden is not None and tax_burden > 0 and interest_burden > 0:
            score += 1
        else:
            flags.append("Tax or interest burden is distorting profitability.")

        explanation = (
            "Decomposes ROE into tax burden, interest burden, operating margin, "
            "asset turnover, and equity multiplier."
        )

        return AnalyzerResult(
            analyzer_name=self.name,
            score=score,
            max_score=self.max_score,
            status="strong" if score >= 8 else "review",
            flags=flags,
            explanation=explanation,
        )

