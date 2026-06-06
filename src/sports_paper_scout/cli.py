from .scout import Paper, rank_papers


def main() -> int:
    papers = [
        Paper(
            "demo-1",
            "Heavy resistance training and sprint acceleration",
            "Randomized trial for trained sprinters.",
            2025,
            "randomized_trial",
            80,
            True,
            False,
        ),
        Paper(
            "demo-2",
            "Endurance nutrition review",
            "Systematic review of endurance fueling.",
            2024,
            "systematic_review",
            1200,
            False,
            False,
        ),
    ]
    for result in rank_papers("sprint resistance training", papers):
        print(result)
    return 0
