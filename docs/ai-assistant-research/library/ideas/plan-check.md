# PlanCheck multi-step plan validator

- Idea ID: `plan-check`
- Decision: provisional_keep
- Problem: AI agents lose constraints, dependencies, and ordering during execution.

## Scores

- Demand: 8
- Competition: 5
- Monetization: 8
- Differentiation: 8
- Strategic Fit: 9
- Total: 7.55

## Target user

Developers, operations teams, and AI agent builders.

## Value proposition

Compile plans into checkable steps before anything runs.

## Differentiation

Deterministic plan compiler, constraint validator, approval gates, and immutable run logs.

## Onboarding

Describe the goal and constraints, review the generated plan graph, then approve execution.

## Visual design

Technical interface with a clear plan graph, status colors, and accessible labels.

## Art direction

Dark developer aesthetic with minimal decoration.

## Monetization

Developer subscription with usage-based pricing and enterprise audit plans.

## API architecture

Goal parser -> planner -> constraint compiler -> validator -> approval gateway -> executor -> event log.

## Safety

No execution before approval; use sandboxes, least privilege, and immutable logs.

## Evaluation

Invalid-plan detection rate, constraint violation rate, retry success, and approval coverage.

## Core screens

- Goal
- Plan graph
- Validation
- Approval
- Run log

## User flow

1. Goal
2. Generate plan
3. Validate dependencies
4. Approve
5. Execute steps
6. Log results
7. Retry invalid steps

## Sources

- [PlanCompiler deterministic architecture](https://arxiv.org/html/2604.13092)
