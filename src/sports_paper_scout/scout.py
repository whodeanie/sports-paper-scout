from dataclasses import dataclass
import math
import re
from typing import Iterable, List


EVIDENCE_WEIGHTS = {
    "systematic_review": 1.0,
    "meta_analysis": 1.0,
    "randomized_trial": 0.85,
    "cohort": 0.65,
    "case_control": 0.55,
    "observational": 0.45,
    "expert_opinion": 0.2,
}


@dataclass(frozen=True)
class Paper:
    paper_id: str
    title: str
    abstract: str
    year: int
    study_type: str
    sample_size: int
    has_open_data: bool
    has_code: bool


@dataclass(frozen=True)
class RankedPaper:
    paper: Paper
    score: float
    relevance_score: float
    evidence_score: float
    reproducibility_score: float
    reasons: List[str]


def _terms(text: str) -> set:
    return set(re.findall(r"[a-z0-9]+", text.lower()))


def rank_papers(query: str, papers: Iterable[Paper], current_year: int = 2026) -> List[RankedPaper]:
    query_terms = _terms(query)
    ranked = []
    for paper in papers:
        paper_terms = _terms(paper.title + " " + paper.abstract)
        overlap = query_terms & paper_terms
        if not overlap:
            continue

        relevance = len(overlap) / max(len(query_terms), 1)
        evidence = EVIDENCE_WEIGHTS.get(paper.study_type, 0.3)
        reproducibility = (int(paper.has_open_data) + int(paper.has_code)) / 2
        recency = max(0.0, 1 - max(current_year - paper.year, 0) / 10)
        sample = min(math.log10(max(paper.sample_size, 1)) / 3, 1)
        score = round(
            relevance * 0.45
            + evidence * 0.25
            + reproducibility * 0.15
            + recency * 0.1
            + sample * 0.05,
            4,
        )
        reasons = ["query_match", "evidence_design"]
        if reproducibility:
            reasons.append("reproducibility_artifacts")
        if recency >= 0.8:
            reasons.append("recent")
        ranked.append(
            RankedPaper(
                paper=paper,
                score=score,
                relevance_score=round(relevance, 4),
                evidence_score=evidence,
                reproducibility_score=reproducibility,
                reasons=reasons,
            )
        )
    return sorted(ranked, key=lambda item: (-item.score, item.paper.paper_id))
