# ScienceLoop

ScienceLoop is a small, reproducible laboratory for studying how experiment-selection policies behave under hard budgets and model misspecification.

It compares greedy information gain with adaptive lookahead while keeping hidden truth outside policy messages. The public edition contains synthetic worlds only: no personal data, private prompts, model credentials, or unpublished benchmark labels.

## Quick start

```bash
python -m scienceloop.cli --seed 7 --worlds 40 --budgets 3 6 10 14
python -m unittest discover -s tests
```

The command emits a JSON report with complete population accounting. Failed and abstained runs remain in the denominator.

## Research question

When is another measurement, a calibration step, or an enabling setup action worth buying? ScienceLoop makes the distinction between internal uncertainty reduction and externally scored accuracy explicit.

## Public web laboratory

Open the interactive project page: https://agentzeta.github.io/scienceloop-public/

## Limits

Synthetic results are not evidence of real-world scientific performance. The simulator is a transparent test bed for policy logic and evaluation design.

MIT licensed.
