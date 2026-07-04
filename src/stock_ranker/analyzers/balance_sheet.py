from __future__ import annotations

from stock_ranker.analyzers.base import Analyzer
from stock_ranker.math_utils import safe_divide
from stock_ranker.models import AnalyzerResult, CompanySnapshot


class BalanceSheetAnalyzer(Analyzer):
    name = "balance_sheet"
    max_score = 15

    def analyze(self, snapshot: CompanySnapshot) -> AnalyzerResult:
        latest = snapshot.latest_balance()
        score = 0
        flags: list[str] = []

        current_ratio = safe_divide(latest.current_assets, latest.current_liabilities)
        debt_to_assets = safe_divide(latest.total_debt, latest.total_assets)
        goodwill_to_equity = safe_divide(latest.goodwill + latest.intangible_assets, latest.shareholder_equity)

        if current_ratio is not None and current_ratio >= 2.5:
            score += 4
        elif current_ratio is not None and current_ratio >= 2:
            score += 3
        else:
            flags.append("Current ratio is below the preferred threshold.")

        if latest.long_term_debt < latest.working_capital:
            score += 4
        else:
            flags.append("Long-term debt is higher than working capital.")

        if debt_to_assets is not None and debt_to_assets <= 0.25:
            score += 4
        elif debt_to_assets is not None and debt_to_assets <= 0.5:
            score += 2
        else:
            flags.append("Debt/assets is above 50%.")

        if goodwill_to_equity is not None and goodwill_to_equity < 0.2:
            score += 3
        elif goodwill_to_equity is not None and goodwill_to_equity < 0.5:
            score += 1
        else:
            flags.append("Goodwill and intangibles are high relative to equity.")

        return AnalyzerResult(
            analyzer_name=self.name,
            score=score,
            max_score=self.max_score,
            status="strong" if score >= 12 else "review",
            flags=flags,
            explanation="Scores liquidity, leverage, working capital, and goodwill/intangible exposure.",
        )

