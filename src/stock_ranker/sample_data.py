from __future__ import annotations

from stock_ranker.models import BalanceSheet, CashFlowStatement, Company, CompanySnapshot, IncomeStatement


def _income(period_index: int, revenue_base: float, eps: float = 0.42) -> IncomeStatement:
    revenue = revenue_base * (1 + period_index * 0.012)
    gross_profit = revenue * 0.42
    operating_income = revenue * 0.22
    net_income = revenue * 0.17
    return IncomeStatement(
        period=f"Q{period_index + 1}",
        revenue=revenue,
        gross_profit=gross_profit,
        operating_income=operating_income,
        net_income=net_income,
        eps=eps + period_index * 0.01,
        cogs=revenue - gross_profit,
        ebit=operating_income,
        pretax_income=operating_income * 0.94,
        tax_expense=operating_income * 0.18,
        interest_expense=operating_income * 0.06,
        research_and_development=revenue * 0.09,
    )


def _balance(period_index: int, asset_base: float) -> BalanceSheet:
    current_assets = asset_base * (0.45 + period_index * 0.002)
    current_liabilities = asset_base * 0.17
    total_assets = asset_base * (1 + period_index * 0.006)
    return BalanceSheet(
        period=f"Q{period_index + 1}",
        current_assets=current_assets,
        current_liabilities=current_liabilities,
        total_assets=total_assets,
        total_debt=asset_base * 0.22,
        long_term_debt=asset_base * 0.12,
        shareholder_equity=asset_base * 0.58,
        accounts_receivable=asset_base * (0.08 + period_index * 0.0005),
        inventory=asset_base * (0.06 + period_index * 0.0003),
        accounts_payable=asset_base * 0.045,
        goodwill=asset_base * 0.04,
        intangible_assets=asset_base * 0.03,
    )


def _cash_flow(period_index: int, cfo_base: float) -> CashFlowStatement:
    cfo = cfo_base * (1 + period_index * 0.01)
    capex = cfo * 0.35
    dividends = -(cfo * 0.22)
    return CashFlowStatement(period=f"Q{period_index + 1}", cfo=cfo, capex=capex, dividends_paid=dividends)


def load_sample_snapshots() -> list[CompanySnapshot]:
    strong = CompanySnapshot(
        company=Company(
            ticker="GOOD",
            name="Good Semi Components",
            country="Taiwan",
            exchange="TWSE",
            industry="Semiconductors",
            market_cap=18_000_000_000,
            credit_rating="A-",
            dividend_yield=0.032,
            dividend_years=28,
            price_to_book=0.78,
        ),
        income_statements=[_income(index, 1_000_000_000) for index in range(20)],
        balance_sheets=[_balance(index, 12_000_000_000) for index in range(20)],
        cash_flows=[_cash_flow(index, 250_000_000) for index in range(20)],
    )

    rejected = CompanySnapshot(
        company=Company(
            ticker="HYPE",
            name="Hype AI Chip Design",
            country="United States",
            exchange="NASDAQ",
            industry="Semiconductors",
            market_cap=130_000_000_000,
            credit_rating=None,
            dividend_yield=0.0,
            dividend_years=0,
            price_to_book=9.4,
        ),
        income_statements=[_income(index, 2_000_000_000, eps=-0.1) for index in range(20)],
        balance_sheets=[_balance(index, 18_000_000_000) for index in range(20)],
        cash_flows=[_cash_flow(index, 120_000_000) for index in range(20)],
    )

    review = CompanySnapshot(
        company=Company(
            ticker="VALUE",
            name="Value Wafer Equipment",
            country="Japan",
            exchange="TSE",
            industry="Semiconductor Equipment",
            market_cap=9_000_000_000,
            credit_rating="BBB",
            dividend_yield=0.025,
            dividend_years=22,
            price_to_book=0.92,
        ),
        income_statements=[_income(index, 750_000_000) for index in range(20)],
        balance_sheets=[_balance(index, 8_000_000_000) for index in range(20)],
        cash_flows=[_cash_flow(index, 150_000_000) for index in range(20)],
    )

    return [strong, rejected, review]

