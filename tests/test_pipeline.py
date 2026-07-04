from stock_ranker.pipeline import RankingPipeline
from stock_ranker.sample_data import load_sample_snapshots


def test_pipeline_ranks_only_companies_that_pass_hard_screen() -> None:
    rankings = RankingPipeline().rank(load_sample_snapshots())

    tickers = [company.ticker for company in rankings]

    assert "GOOD" in tickers
    assert "VALUE" in tickers
    assert "HYPE" not in tickers


def test_rankings_are_sorted_by_total_score() -> None:
    rankings = RankingPipeline().rank(load_sample_snapshots())
    scores = [company.total_score for company in rankings]

    assert scores == sorted(scores, reverse=True)


def test_ranked_company_has_analyzer_breakdown_and_hard_screen() -> None:
    [top_company, *_] = RankingPipeline().rank(load_sample_snapshots())

    assert top_company.hard_screen.passed
    assert top_company.analyzer_results
    assert top_company.total_score > 0


def test_pipeline_includes_dupont_analyzer() -> None:
    [top_company, *_] = RankingPipeline().rank(load_sample_snapshots())
    analyzer_names = {result.analyzer_name for result in top_company.analyzer_results}

    assert "dupont" in analyzer_names
