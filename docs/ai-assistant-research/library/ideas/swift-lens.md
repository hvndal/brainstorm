# SwiftLens SwiftUI accessibility review

- Idea ID: `swift-lens`
- Decision: provisional_keep
- Problem: SwiftUI is not accessible by default and developers miss issues.

## Scores

- Demand: 8
- Competition: 4
- Monetization: 7
- Differentiation: 9
- Strategic Fit: 8
- Total: 7.2

## Target user

iOS developers and accessibility-minded product teams.

## Value proposition

Find accessibility issues in SwiftUI code and get patch-ready fixes.

## Differentiation

Static SwiftUI analysis, Apple HIG rules, patch-ready snippets, and accessibility test checklists.

## Onboarding

Add Swift files or a project, choose accessibility rules, and review prioritized issues.

## Visual design

Developer-friendly interface with clear severity levels and an accessible UI itself.

## Art direction

Dark and light developer themes with minimal decoration.

## Monetization

Indie pro subscription with team and enterprise licenses.

## API architecture

Swift parser -> rule engine -> patch generator -> test runner -> report export; local or cloud APIs allowed.

## Safety

No automated app changes without review; require tests and do not claim linting guarantees accessibility.

## Evaluation

Issue precision/recall, patch compile rate, VoiceOver test pass rate, and developer adoption.

## Core screens

- Project
- Issues
- Fix preview
- Test checklist

## User flow

1. Add code
2. Analyze
3. Review issues
4. Apply patch
5. Run VoiceOver and Dynamic Type tests
6. Export report

## Sources

- [Deque SwiftUI accessibility guidance](https://www.deque.com/blog/swiftui-accessibility-goodies-gotchas-part-1/)
