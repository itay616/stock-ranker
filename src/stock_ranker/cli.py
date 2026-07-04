from __future__ import annotations

from stock_ranker.pipeline import RankingPipeline
from stock_ranker.sample_data import load_sample_snapshots


def main() -> None:
    rankings = RankingPipeline().rank(load_sample_snapshots())
    for index, company in enumerate(rankings, start=1):
        print(f"{index}. {company.ticker} - {company.name}: {company.total_score}/100")
        if company.red_flags:
            print("   Red flags:")
            for flag in company.red_flags:
                print(f"   - {flag}")


if __name__ == "__main__":
    main()

