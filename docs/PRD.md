# Sports Paper Scout PRD

## Product

Sports Paper Scout helps coaches, analysts, and performance teams find the most
decision-relevant research without treating every paper as equally strong.

## Problem

Search results optimize for text match and popularity. Sports teams need to
also see study design, population size, recency, open-data signals, and the
reason a paper was ranked.

## Goals

- Rank sports-science papers with an inspectable scoring policy.
- Separate relevance, evidence quality, and reproducibility signals.
- Return explicit reasons with every result.
- Keep provider and metadata-source integrations replaceable.

## Non-goals

- Claiming that ranking quality is peer review.
- Producing medical advice.
- Scraping publisher content or bypassing paywalls.

## Architecture

```mermaid
flowchart LR
  A[Metadata providers] --> B[Normalized paper records]
  B --> C[Query relevance]
  B --> D[Evidence policy]
  B --> E[Reproducibility signals]
  C --> F[Explainable ranker]
  D --> F
  E --> F
  F --> G[Scout results]
```

## Success Criteria

- Irrelevant papers are excluded.
- Every ranked result includes scoring reasons.
- Study design and reproducibility remain separate inspectable dimensions.
- Tests and demo run without external services.
