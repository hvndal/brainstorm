# ClaimGround

- Idea ID: `claim-ground`
- Decision: provisional_keep
- Problem: LLMs hallucinate and citations can be wrong; claims need claim-level evidence checks.

## Scores

- Demand: 8
- Competition: 5
- Monetization: 8
- Differentiation: 8
- Strategic Fit: 8
- Total: 7.4

## Target user

Researchers, lawyers, journalists, and students who need verifiable answers.

## Value proposition

Every claim comes with clickable evidence and a support verdict.

## Differentiation

Claim-level evidence graph, source-quality scoring, contradiction detection, and exportable cited answers.

## Onboarding

Upload documents or paste a question, choose sources, and review claim-by-claim evidence.

## Visual design

Calm high-contrast interface with clear citation colors and accessible text.

## Art direction

Neutral, precise, and free of distracting graphics.

## Monetization

Freemium with pro team plans and enterprise audit exports.

## API architecture

Web search and PDF APIs -> chunking/embeddings -> claim extraction -> source retrieval -> claim-source matching -> verdicts -> UI/export.

## Safety

No legal or medical advice; require human review, cite sources, and flag uncertainty.

## Evaluation

PARCEL-style claim benchmarks, citation precision/recall, hallucination rate, and user correction rate.

## Core screens

- Ask
- Evidence map
- Source checker
- Export

## User flow

1. Ask
2. Draft claims
3. Inspect evidence per claim
4. Verify or correct
5. Export cited answer

## Sources

- [PARCEL claim-level hallucination benchmark](https://arxiv.org/html/2610.10971v1)
