# ScienceLoop Public

ScienceLoop is a public, auditable test bed for studying which experiment a research agent should buy next under a hard budget. It accompanies the paper **“When Is an Extra Inference Pass Worth Buying?”**

[Interactive public laboratory](https://agentzeta.github.io/scienceloop-public/)

This release is intentionally narrower than a claim of autonomous science. It provides evaluation definitions, analysis utilities and a publication-safe manuscript. The reported worlds are synthetic and developer-designed.

## What the review changed

- The lookahead and greedy policies are identified as programmatic planners.
- “Completion frontier” is replaced by a stochastic completion threshold; fixed deterministic sequences have only their total cost.
- Results now report spend and declaration precision alongside counts.
- Budget-14 differences are labelled as spend-confounded until a matched-spend comparison is run.
- The likelihood-shift Brier result is descriptive until intervals, a prior baseline and reliability/resolution decomposition are reported.
- Required follow-ups are encoded as an integer budget sweep, setup ablation and matched-spend analysis.

## Public files

- `paper/article.tex`: revised manuscript.
- `scienceloop/analysis.py`: precision, cost-per-correct, matched-spend pairing, Brier decomposition and skill-score utilities.
- `tests/test_analysis.py`: deterministic tests for the published analysis contract.
- `docs/ANALYSIS_PROTOCOL.md`: minimum reporting protocol for the next evaluation.

## Run

```bash
python -m unittest discover -s tests -v
```

## Claims boundary

This repository does not contain a verified devnet service, a laboratory controller or evidence that the policies improve real scientific research. It is research software for controlled evaluation.

MIT License.
