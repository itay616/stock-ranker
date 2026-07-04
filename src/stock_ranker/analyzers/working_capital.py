from __future__ import annotations

from stock_ranker.analyzers.base import Analyzer
from stock_ranker.math_utils import is_rising, safe_divide
from stock_ranker.models import AnalyzerResult, CompanySnapshot


class WorkingCapitalAnalyzer(Analyzer):
    name = "working_capital"
    max_score = 10

    def analyze(self, snapshot: CompanySnapshot) -> AnalyzerResult:
        periods = min(len(snapshot.balance_sheets), len(snapshot.income_statements), 8)
        balance_sheets = snapshot.balance_sheets[-periods:]
        income_statements = snapshot.income_statements[-periods:]

        dso_values: list[float] = []
        dio_values: list[float] = []
        dpo_values: list[float] = []
        flags: list[str] = []
        score = 10

        for balance, income in zip(balance_sheets, income_statements, strict=True):
            dso = safe_divide(balance.accounts_receivable, income.revenue)
            dio = safe_divide(balance.inventory, income.cogs)
            dpo = safe_divide(balance.accounts_payable, income.cogs)
            if dso is not None:
                dso_values.append(dso * 90)
            if dio is not None:
                dio_values.append(dio * 90)
            if dpo is not None:
                dpo_values.append(dpo * 90)

        if is_rising(dso_values):
            score -= 3
            flags.append("DSO is rising, which may indicate slower customer collections.")
        if is_rising(dio_values):
            score -= 3
            flags.append("DIO is rising, which may indicate inventory buildup.")
        if is_rising(dpo_values):
            score -= 2
            flags.append("DPO is rising, which may indicate supplier payment delays.")

        latest_working_capital = balance_sheets[-1].working_capital
        prior_working_capital = balance_sheets[0].working_capital
        if latest_working_capital <= 0 or latest_working_capital < prior_working_capital * 0.75:
            score -= 2
            flags.append("Working capital weakened materially.")

        score = max(score, 0)
        return AnalyzerResult(
            analyzer_name=self.name,
            score=score,
            max_score=self.max_score,
            status="strong" if score >= 8 else "review",
            flags=flags,
            explanation="Scores DSO, DIO, DPO, and working capital direction.",
        )

