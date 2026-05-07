# SC4003 Assignment 2 — Three-Player Iterated Prisoner's Dilemma

Author: Student ()

## Submission Files (hand these in to NTULearn)

Inside `submission/`:
- `student_Player.java` — the strategy class
- `student_Player.pdf` — the 3-page report

## Supporting Files (evidence, not submitted)

- `TournamentHarness.java` — 21-player meta tournament harness (12 strategy variants + 5 meta-opponents)
- `BaselineEval.java` — focused 7-player tournament vs the 6 instructor baselines, with head-to-head matrix
- `AblationStudy.java` — systematic ablation (variants B–G), 1 000 iterations each
- `IntegrationTest.java` — original `ThreePrisonersDilemma.java` with `student_Player` spliced in; rank-1 integration-verified
- `report.md` — Markdown source for the PDF (compile with `pandoc report.md -o student_Player.pdf --pdf-engine=xelatex`)
- `final_tournament.txt`, `final_baseline.txt` — raw stdout from the 1 000-iter final runs cited in the report

## Reproduce

```bash
# Compile
javac TournamentHarness.java BaselineEval.java AblationStudy.java IntegrationTest.java

# 21-player meta tournament (1000 iter, ~18s)
java TournamentHarness 1000

# 6-baseline focused evaluation (1000 iter, ~3s)
java BaselineEval 1000

# Ablation study (7 × 1000 iter, ~10s)
java AblationStudy 1000

# Original instructor harness with student spliced in
java IntegrationTest
```

## Headline Results (1 000 iterations)

| Evaluation                    | student rank | Mean vs Tolerant |
|-------------------------------|-------------------|------------------|
| 6 instructor baselines        | **1 / 7**         | +0.03            |
| 21-player meta tournament     | top-5 (noise)     | within 0.7       |
| Integration (original harness)| **1 / 7**         | +5.19            |
