from __future__ import annotations

from typing import Protocol

from stock_ranker.models import CompanySnapshot, HardScreenResult, RuleResult


class Rule(Protocol):
    name: str

    def evaluate(self, snapshot: CompanySnapshot) -> RuleResult:
        ...


class HardScreen:
    def __init__(self, rules: list[Rule]) -> None:
        self.rules = rules

    def run(self, snapshot: CompanySnapshot) -> HardScreenResult:
        results = [rule.evaluate(snapshot) for rule in self.rules]
        return HardScreenResult(
            passed=all(result.passed for result in results),
            rules=results,
        )
