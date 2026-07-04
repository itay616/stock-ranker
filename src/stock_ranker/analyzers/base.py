from __future__ import annotations

from abc import ABC, abstractmethod

from stock_ranker.models import AnalyzerResult, CompanySnapshot


class Analyzer(ABC):
    name: str
    max_score: float

    @abstractmethod
    def analyze(self, snapshot: CompanySnapshot) -> AnalyzerResult:
        raise NotImplementedError

