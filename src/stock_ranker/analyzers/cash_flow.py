from __future__ import annotations

from stock_ranker.analyzers.base import Analyzer
from stock_ranker.math_utils import count_positive, growth_rate, safe_divide, standard_deviation
from stock_ranker.models import AnalyzerResult, CompanySnapshot


class CashFlowAnalyzer(Analyzer):
    name = "cash_flow"
    max_score = 20

    def analyze(self, snapshot: CompanySnapshot) -> AnalyzerResult:
        recent_cash_flows = snapshot.cash_flows[-20:]
        recent_income = snapshot.income_statements[-20:]
        cfo_values = [statement.cfo for statement in recent_cash_flows]
        fcf_values = [statement.fcf for statement in recent_cash_flows]
        net_income_values = [statement.net_income for statement in recent_income]

        score = 0
        flags: list[str] = []

        positive_cfo = count_positive(cfo_values)
        if positive_cfo == len(cfo_values):
            score += 5
        elif positive_cfo >= len(cfo_values) - 2:
            score += 3
        else:
            flags.append("CFO was negative too often in the last 20 quarters.")

        positive_fcf = count_positive(fcf_values)
        if positive_fcf == len(fcf_values):
            score += 5
        elif positive_fcf >= len(fcf_values) - 2:
            score += 3
        else:
            flags.append("FCF was negative too often in the last 20 quarters.")

        current_ttm_cfo = sum(cfo_values[-4:])
        prior_ttm_cfo = sum(cfo_values[-8:-4])
        cfo_growth = growth_rate(current_ttm_cfo, prior_ttm_cfo)
        if cfo_growth is not None and cfo_growth > 0:
            score += 3
        elif cfo_growth is not None and cfo_growth < -0.2:
            flags.append("TTM CFO declined more than 20% year over year.")

        current_ttm_net_income = sum(net_income_values[-4:])
        cfo_to_income = safe_divide(current_ttm_cfo, current_ttm_net_income)
        if cfo_to_income is not None and cfo_to_income >= 1:
            score += 4
        elif cfo_to_income is not None and cfo_to_income >= 0.8:
            score += 2
        else:
            flags.append("CFO is weak compared with net income.")

        average_cfo = sum(cfo_values) / len(cfo_values) if cfo_values else 0
        if average_cfo > 0:
            volatility = standard_deviation(cfo_values) / average_cfo
            if volatility < 0.35:
                score += 3
            elif volatility < 0.7:
                score += 1
            else:
                flags.append("CFO is highly volatile.")

        return AnalyzerResult(
            analyzer_name=self.name,
            score=score,
            max_score=self.max_score,
            status="strong" if score >= 16 else "review",
            flags=flags,
            explanation="Scores CFO consistency, FCF consistency, CFO growth, CFO/net income, and CFO volatility.",
        )

