# Uncertain calibrated confidence assistant

- Idea ID: `uncertain`
- Decision: provisional_keep
- Problem: LLMs are overconfident and hide uncertainty.

## Scores

- Demand: 8
- Competition: 5
- Monetization: 7
- Differentiation: 8
- Strategic Fit: 8
- Total: 7.2

## Target user

Analysts, educators, high-stakes decision-makers, and AI product teams.

## Value proposition

Know when an answer is uncertain and why.

## Differentiation

Calibrated confidence, evidence-quality scoring, alternative interpretations, and deliberate abstention.

## Onboarding

Connect an assistant or paste an answer, then inspect confidence, evidence, and alternatives.

## Visual design

Clear confidence indicators with text and color, avoiding misleading precision.

## Art direction

Neutral, transparent, and free of false precision.

## Monetization

API/SDK subscription for product teams and pro plans for analysts.

## API architecture

Input answer and evidence -> calibration model -> evidence scorer -> alternative generator -> explanation UI/API.

## Safety

Confidence is heuristic rather than a probability; require sources and allow abstention.

## Evaluation

Calibration error, abstention precision, user trust, and high-stakes error rate.

## Core screens

- Answer
- Confidence
- Evidence
- Alternatives
- Abstain

## User flow

1. Answer
2. Confidence breakdown
3. Explore alternatives
4. Request more sources or abstain
5. Export explanation

## Sources

- [MIT teaching AI to say I am not sure](https://news.mit.edu/2026/teaching-ai-models-to-say-im-not-sure-0422)
