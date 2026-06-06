# Sports Paper Scout

An explainable discovery and evidence-ranking engine for sports-science papers.
It ranks papers by query relevance, evidence design, recency, sample size, and
reproducibility signals without hiding the scoring logic behind an LLM.

```bash
PYTHONPATH=src python3 -m sports_paper_scout
python3 -m pytest
```

See [docs/PRD.md](docs/PRD.md) for the product and architecture decisions.
