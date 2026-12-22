# Effect sizes and reporting

Read when writing up the result of a statistical test or comparing how large two effects are.

Summarized from K-Dense `scientific-agent-skills` `statistical-analysis` (MIT, pinned e4e38c1). No failure has been recorded yet, so this entry is ranked Needs a case.

- **Report size and uncertainty with every test:** a p-value measures incompatibility with the null model, not the size or importance of an effect.
- **Common measures and conventional small / medium / large values:** Cohen's d 0.2 / 0.5 / 0.8; partial eta squared 0.01 / 0.06 / 0.14; correlation r 0.1 / 0.3 / 0.5; regression R squared 0.02 / 0.13 / 0.26; Cramér's V for a 2 x 2 table 0.1 / 0.3 / 0.5. These are conventions; judge size in context.
- **Give a confidence interval for the effect size,** computed on the rows actually analysed after the missing-data rule. In pingouin, compute_esci returns the interval; compute_effsize_from_t gives only the point value.
- **Write-up contents:** test name and sidedness, statistic with degrees of freedom, exact p-value, effect size with its interval, the n analysed, and the assumption checks done.
