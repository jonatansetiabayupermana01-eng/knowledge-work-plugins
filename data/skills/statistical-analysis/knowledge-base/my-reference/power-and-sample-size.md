# Power and sample size

Read when someone asks how many observations, users or subjects a study or test needs, or what effect a finished study could have detected.

Summarized from K-Dense `scientific-agent-skills` `statistical-power` (MIT, pinned e4e38c1). No failure has been recorded yet, so this entry is ranked Needs a case.

- **Effect size first:** base it on the smallest effect that would change a decision. Use a pilot or earlier study only with its uncertainty in mind, since small or selected studies overstate effects. Cohen's small, medium and large are a last resort; say so when used.
- **Give a range, not one number:** recompute the required n over a plausible range of effect sizes and show a power curve.
- **Defaults to state:** two-sided alpha 0.05 and power 0.80, or 0.90 for confirmatory work.
- **Closed form when it fits:** statsmodels covers two-sample and paired t-tests, one-way ANOVA (Cohen's f), proportions (Cohen's h), correlation and chi-square (w). Example: d = 0.5, alpha 0.05, power 0.80 needs about 64 per group.
- **Simulate otherwise:** for logistic or count models, mixed models, clustered or survival designs, generate data from the assumed truth, run the exact planned analysis, repeat at least 1,000 times, and report the share of significant runs with its Monte Carlo interval. Check the false-positive rate under the null first.
- **Adjustments:** power each test at the corrected alpha when several hypotheses are tested; enrol n / (1 - dropout rate); for equal clusters multiply by 1 + (m - 1) x ICC, or simulate.
- **No observed power after the fact:** it only restates the p-value. Report the minimum detectable effect at the achieved n, or the confidence interval of the effect.
- **Report every input** (effect and why, alpha, sidedness, power, test, software version, dropout).
