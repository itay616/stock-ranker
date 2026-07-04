from __future__ import annotations

from stock_ranker.models import CompanySnapshot, RuleResult


class BaseRule:
    name = "base_rule"

    def result(self, passed: bool, message: str) -> RuleResult:
        return RuleResult(name=self.name, passed=passed, message=message)


class ChipIndustryRule(BaseRule):
    name = "chip_industry"

    def evaluate(self, snapshot: CompanySnapshot) -> RuleResult:
        industry = snapshot.company.industry.lower()
        passed = any(term in industry for term in ["semiconductor", "chip", "integrated circuit"])
        return self.result(passed, f"Industry is {snapshot.company.industry}.")


class UsOrAsiaListingRule(BaseRule):
    name = "us_or_asia_listing"

    asian_markets = {"TSE", "TWSE", "KRX", "HKEX", "SSE", "SZSE", "SGX", "NSE", "BSE"}
    us_markets = {"NYSE", "NASDAQ", "AMEX"}

    def evaluate(self, snapshot: CompanySnapshot) -> RuleResult:
        exchange = snapshot.company.exchange.upper()
        passed = exchange in self.us_markets or exchange in self.asian_markets
        return self.result(passed, f"Exchange is {snapshot.company.exchange}.")


class MarketCapBelowRule(BaseRule):
    name = "market_cap_below_limit"

    def __init__(self, limit: float = 100_000_000_000) -> None:
        self.limit = limit

    def evaluate(self, snapshot: CompanySnapshot) -> RuleResult:
        passed = snapshot.company.market_cap < self.limit
        return self.result(passed, f"Market cap is {snapshot.company.market_cap:,.0f}.")


class PositiveCreditRatingRule(BaseRule):
    name = "positive_credit_rating"

    positive_ratings = {
        "AAA",
        "AA+",
        "AA",
        "AA-",
        "A+",
        "A",
        "A-",
        "BBB+",
        "BBB",
        "BBB-",
    }

    def evaluate(self, snapshot: CompanySnapshot) -> RuleResult:
        rating = snapshot.company.credit_rating
        passed = rating in self.positive_ratings
        return self.result(passed, f"Credit rating is {rating or 'missing'}.")


class DividendYieldRule(BaseRule):
    name = "dividend_yield_above_2_percent"

    def evaluate(self, snapshot: CompanySnapshot) -> RuleResult:
        passed = snapshot.company.dividend_yield > 0.02
        return self.result(passed, f"Dividend yield is {snapshot.company.dividend_yield:.2%}.")


class DividendHistoryRule(BaseRule):
    name = "dividend_history_at_least_20_years"

    def evaluate(self, snapshot: CompanySnapshot) -> RuleResult:
        passed = snapshot.company.dividend_years >= 20
        return self.result(passed, f"Dividend history is {snapshot.company.dividend_years} years.")


class DebtRatioRule(BaseRule):
    name = "debt_ratio_below_50_percent"

    def evaluate(self, snapshot: CompanySnapshot) -> RuleResult:
        latest = snapshot.latest_balance()
        debt_ratio = latest.total_debt / latest.total_assets if latest.total_assets else 1
        return self.result(debt_ratio <= 0.5, f"Debt/assets is {debt_ratio:.2%}.")


class PriceBelowBookRule(BaseRule):
    name = "price_below_book"

    def evaluate(self, snapshot: CompanySnapshot) -> RuleResult:
        passed = snapshot.company.price_to_book < 1
        return self.result(passed, f"Price/book is {snapshot.company.price_to_book:.2f}.")


class CurrentAssetsTwiceLiabilitiesRule(BaseRule):
    name = "current_assets_twice_current_liabilities"

    def evaluate(self, snapshot: CompanySnapshot) -> RuleResult:
        latest = snapshot.latest_balance()
        passed = latest.current_assets >= 2 * latest.current_liabilities
        return self.result(
            passed,
            f"Current assets/current liabilities is {latest.current_assets / latest.current_liabilities:.2f}.",
        )


class LongTermDebtBelowWorkingCapitalRule(BaseRule):
    name = "long_term_debt_below_working_capital"

    def evaluate(self, snapshot: CompanySnapshot) -> RuleResult:
        latest = snapshot.latest_balance()
        passed = latest.long_term_debt < latest.working_capital
        return self.result(passed, f"Long-term debt is {latest.long_term_debt:,.0f}; working capital is {latest.working_capital:,.0f}.")


class PositiveCfoRule(BaseRule):
    name = "positive_cfo"

    def evaluate(self, snapshot: CompanySnapshot) -> RuleResult:
        recent = snapshot.cash_flows[-20:]
        negative_count = sum(1 for statement in recent if statement.cfo <= 0)
        passed = negative_count <= 2
        return self.result(passed, f"CFO was non-positive in {negative_count} of {len(recent)} quarters.")


class PositiveFcfRule(BaseRule):
    name = "positive_fcf"

    def evaluate(self, snapshot: CompanySnapshot) -> RuleResult:
        recent = snapshot.cash_flows[-20:]
        negative_count = sum(1 for statement in recent if statement.fcf <= 0)
        passed = negative_count <= 2
        return self.result(passed, f"FCF was non-positive in {negative_count} of {len(recent)} quarters.")


class PositiveEpsRule(BaseRule):
    name = "positive_eps_last_10_years"

    def evaluate(self, snapshot: CompanySnapshot) -> RuleResult:
        recent = snapshot.income_statements[-40:]
        negative_count = sum(1 for statement in recent if statement.eps <= 0)
        passed = negative_count == 0
        return self.result(passed, f"EPS was non-positive in {negative_count} of {len(recent)} quarters.")


def default_rules() -> list[BaseRule]:
    return [
        ChipIndustryRule(),
        UsOrAsiaListingRule(),
        MarketCapBelowRule(),
        PositiveCreditRatingRule(),
        DividendYieldRule(),
        DividendHistoryRule(),
        DebtRatioRule(),
        PriceBelowBookRule(),
        CurrentAssetsTwiceLiabilitiesRule(),
        LongTermDebtBelowWorkingCapitalRule(),
        PositiveCfoRule(),
        PositiveFcfRule(),
        PositiveEpsRule(),
    ]

