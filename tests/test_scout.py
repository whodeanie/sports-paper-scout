from sports_paper_scout import Paper, rank_papers


PAPERS = [
    Paper(
        paper_id="rct-1",
        title="Heavy resistance training and sprint acceleration",
        abstract="Randomized trial of resistance training for sprint acceleration.",
        year=2025,
        study_type="randomized_trial",
        sample_size=80,
        has_open_data=True,
        has_code=False,
    ),
    Paper(
        paper_id="review-1",
        title="Nutrition strategies for endurance athletes",
        abstract="A systematic review of carbohydrate intake in endurance sport.",
        year=2024,
        study_type="systematic_review",
        sample_size=1200,
        has_open_data=False,
        has_code=False,
    ),
]


def test_ranks_relevant_paper_first():
    ranked = rank_papers("sprint resistance training", PAPERS)
    assert ranked[0].paper.paper_id == "rct-1"
    assert "query_match" in ranked[0].reasons


def test_reproducibility_signals_are_visible():
    ranked = rank_papers("sprint", PAPERS)
    assert ranked[0].reproducibility_score == 0.5


def test_no_match_returns_empty_list():
    assert rank_papers("concussion protocol", PAPERS) == []
