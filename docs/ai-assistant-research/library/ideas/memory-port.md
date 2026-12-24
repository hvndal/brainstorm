# MemoryPort unified AI memory portability

- Idea ID: `memory-port`
- Decision: provisional_keep
- Problem: AI memories are locked into individual providers.

## Scores

- Demand: 8
- Competition: 5
- Monetization: 7
- Differentiation: 8
- Strategic Fit: 7
- Total: 7.05

## Target user

Privacy-conscious power users, researchers, and teams switching assistants.

## Value proposition

Take your AI memory with you: inspect, edit, export, and import it.

## Differentiation

Unified memory graph across providers, user-controlled edits and deletions, open export formats, and provider connectors where available.

## Onboarding

Connect providers or upload exports, review the memory graph, and choose what to keep, change, or delete.

## Visual design

Clear privacy controls, simple memory cards, and accessible text.

## Art direction

Calm, trustworthy, and free of dark patterns.

## Monetization

Free basic export with pro unified sync and enterprise data portability.

## API architecture

Provider connectors and export parsers -> memory graph -> edit/delete rules -> open JSON/CSV/Markdown export -> import adapter.

## Safety

No hidden memory sharing; require approval before import/export and respect provider terms.

## Evaluation

Export completeness, import success, deletion verification, and user trust.

## Core screens

- Memory graph
- Edit
- Export
- Import
- Privacy

## User flow

1. Connect
2. Review memories
3. Edit or delete
4. Export open format
5. Import into new assistant
6. Verify

## Sources

- [Can you export your AI memory](https://mypenny.ai/blog/can-you-export-your-ai-memory)
