# Analysis protocol for the next ScienceLoop run

1. Freeze policy definitions, likelihood regimes and the declaration rule before generating evaluation worlds.
2. Run integer budgets 10, 11, 12, 13 and 14 with paired worlds.
3. Repeat the sweep with setup actions disabled.
4. Report realised spend, correct and incorrect declarations, declaration precision and cost per correct declaration for every policy and budget.
5. Report paired contrasts with intervals at each budget; identify the 120-pair denominator for a two-policy contrast.
6. Compare policies at matched realised spend within world. Do not attribute a count difference to planning when spend differs.
7. Report Brier score against the regime-prior forecast, Brier skill score, and reliability, resolution and uncertainty terms.
8. Keep internal entropy reduction separate from external predictive loss.
9. Retain failed, abstained and unselected runs in the denominator.
10. Publish the frozen manifest, seeds, aggregate outcomes and analysis version.
