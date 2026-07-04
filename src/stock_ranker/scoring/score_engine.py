from __future__ import annotations

from stock_ranker.models import AnalyzerResult


class ScoreEngine:
    def score(self, results: list[AnalyzerResult]) -> tuple[float, list[str]]:
        total = sum(result.score for result in results)
        max_total = sum(result.max_score for result in results)
        normalized = round((total / max_total) * 100, 1) if max_total else 0.0
        red_flags = [flag for result in results for flag in result.flags]
        return normalized, red_flags

