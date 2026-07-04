from __future__ import annotations

from dataclasses import dataclass, field
from enum import Enum


class Confidence(str, Enum):
    HIGH = "high"
    MEDIUM = "medium"
    LOW = "low"


@dataclass(frozen=True)
class Company:
    ticker: str
    name: str
    country: str
    exchange: str
    industry: str
    market_cap: float
    credit_rating: str | None
    dividend_yield: float
    dividend_years: int
    price_to_book: float


@dataclass(frozen=True)
class IncomeStatement:
    period: str
    revenue: float
    gross_profit: float
    operating_income: float
    net_income: float
    eps: float
    cogs: float
    ebit: float
    pretax_income: float
    tax_expense: float
    interest_expense: float
    research_and_development: float


@dataclass(frozen=True)
class BalanceSheet:
    period: str
    current_assets: float
    current_liabilities: float
    total_assets: float
    total_debt: float
    long_term_debt: float
    shareholder_equity: float
    accounts_receivable: float
    inventory: float
    accounts_payable: float
    goodwill: float
    intangible_assets: float

    @property
    def working_capital(self) -> float:
        return self.current_assets - self.current_liabilities


@dataclass(frozen=True)
class CashFlowStatement:
    period: str
    cfo: float
    capex: float
    dividends_paid: float

    @property
    def fcf(self) -> float:
        return self.cfo - self.capex


@dataclass(frozen=True)
class CompanySnapshot:
    company: Company
    income_statements: list[IncomeStatement]
    balance_sheets: list[BalanceSheet]
    cash_flows: list[CashFlowStatement]

    def latest_income(self) -> IncomeStatement:
        return self.income_statements[-1]

    def latest_balance(self) -> BalanceSheet:
        return self.balance_sheets[-1]

    def latest_cash_flow(self) -> CashFlowStatement:
        return self.cash_flows[-1]


@dataclass(frozen=True)
class RuleResult:
    name: str
    passed: bool
    message: str


@dataclass(frozen=True)
class HardScreenResult:
    passed: bool
    rules: list[RuleResult]

    @property
    def failed_rules(self) -> list[RuleResult]:
        return [rule for rule in self.rules if not rule.passed]


@dataclass(frozen=True)
class AnalyzerResult:
    analyzer_name: str
    score: float
    max_score: float
    status: str
    flags: list[str] = field(default_factory=list)
    explanation: str = ""
    confidence: Confidence = Confidence.HIGH


@dataclass(frozen=True)
class RankedCompany:
    ticker: str
    name: str
    total_score: float
    hard_screen: HardScreenResult
    analyzer_results: list[AnalyzerResult]
    red_flags: list[str]

