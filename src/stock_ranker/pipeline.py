from __future__ import annotations

from stock_ranker.analyzers import (
    BalanceSheetAnalyzer,
    CashFlowAnalyzer,
    DividendAnalyzer,
    DupontAnalyzer,
    GrowthAnalyzer,
    ValuationAnalyzer,
    WorkingCapitalAnalyzer,
)
from stock_ranker.models import CompanySnapshot, RankedCompany
from stock_ranker.scoring import ScoreEngine
from stock_ranker.screening import HardScreen
from stock_ranker.screening.rules import default_rules


class RankingPipeline:
    def __init__(self) -> None:
        self.hard_screen = HardScreen(default_rules())
        self.analyzers = [
            CashFlowAnalyzer(),
            DividendAnalyzer(),
            BalanceSheetAnalyzer(),
            WorkingCapitalAnalyzer(),
            ValuationAnalyzer(),
            GrowthAnalyzer(),
            DupontAnalyzer(),
        ]
        self.score_engine = ScoreEngine()

    def rank(self, snapshots: list[CompanySnapshot]) -> list[RankedCompany]:
        ranked: list[RankedCompany] = []
        for snapshot in snapshots:
            hard_screen = self.hard_screen.run(snapshot)
            if not hard_screen.passed:
                continue

            analyzer_results = [analyzer.analyze(snapshot) for analyzer in self.analyzers]
            total_score, red_flags = self.score_engine.score(analyzer_results)
            ranked.append(
                RankedCompany(
                    ticker=snapshot.company.ticker,
                    name=snapshot.company.name,
                    total_score=total_score,
                    hard_screen=hard_screen,
                    analyzer_results=analyzer_results,
                    red_flags=red_flags,
                )
            )

        return sorted(ranked, key=lambda company: company.total_score, reverse=True)
