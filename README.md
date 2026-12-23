# brainstorm

## Iterative iOS niche research

This repository includes a standard-library Python workflow for discovering, evaluating, refining, and blueprinting new iOS app ideas with chained prompts.

A curated research snapshot from the latest cross-industry iteration is available in [docs/research](docs/research/README.md).

The workflow chains these stages:

1. Discover niches
2. Verify search demand and keyword evidence
3. Check competition and monetization
4. Reject weak ideas using scored thresholds
5. Refine the strongest niche
6. Define the target user
7. Define the value proposition
8. Define onboarding
9. Define core screens and user flow
10. Define visual design
11. Define art direction
12. Run 20-30 iterative idea refinement rounds

After every stage, a separate cross-check prompt compares the new claims with the existing Markdown research library and master decision log. Unsupported claims and conflicts are saved and injected into the exact next prompt. Localization and internationalization are ignored.

### Industry presets

- `ai`: focused AI software opportunities
- `cooking`: cooking, ingredients, meal planning, and food routines
- `everything`: open-ended research across any industry, with optional `--topic` and `--audience`

Add another JSON file in `brainstorm/presets/` to create another industry preset.

### Requirements

- Python 3.10 or later
- A model command that reads the prompt from stdin and writes the model response to stdout

The package has no third-party Python dependencies. Install it optionally with:

```bash
python -m pip install -e .
```

List presets:

```bash
python -m brainstorm presets
```

Run a workflow:

```bash
python -m brainstorm run \
  --preset ai \
  --output research/ai \
  --rounds 20 \
  --runner-command "your-model-cli"
```

Run cooking research:

```bash
python -m brainstorm run \
  --preset cooking \
  --output research/cooking \
  --rounds 24 \
  --runner-command "your-model-cli"
```

Run open-ended research for a custom niche:

```bash
python -m brainstorm run \
  --preset everything \
  --topic "home organization for renters" \
  --audience "renters with small homes" \
  --output research/home-organization \
  --rounds 30 \
  --runner-command "your-model-cli"
```

`your-model-cli` is a placeholder. Replace it with a command that accepts the prompt on stdin and returns JSON on stdout. Each stage and each cross-check is a separate model call, so a 20-round run makes 62 calls: 11 research/blueprint stages, 20 refinement stages, and 31 cross-checks.

### Output structure

```text
research/<preset>/
  state.json
  rounds/
    round_001/
      prompt.md
      result.md
      result.json
      keyword_evidence.json
      competitor_check.json
      score.json
      decision.json
      open_questions.json
      cross_check.json
      sources.json
      assumptions.json
      round_summary.md
      next_prompt.md
  library/
    niches/
      <niche-slug>.md
    decision_log.md
  blueprint/
    <niche-slug>.md
    <niche-slug>.json
```

Every round summary ends with sources, assumptions, unresolved questions, cross-check findings, and the exact next prompt. The master decision log records every stage and cross-check outcome. The final blueprint includes the selected niche, score, target user, value proposition, onboarding, screens and flow, visual design, art direction, and all refinement history.

### Scoring

Scores use weighted categories:

- Demand: 25%
- Competition opportunity: 20%
- Monetization: 20%
- Differentiation: 20%
- Strategic fit: 15%

A niche is rejected when its total is below 7.0 or any category is below 4.0. The workflow overrides a model decision to keep a weak niche.

### Tests

```bash
python -m unittest discover -s tests -v
```

The end-to-end test uses a fake model runner and verifies all 31 rounds for a 20-round run, including structured artifacts, library pages, cross-check propagation, rejection decisions, and the final blueprint.
