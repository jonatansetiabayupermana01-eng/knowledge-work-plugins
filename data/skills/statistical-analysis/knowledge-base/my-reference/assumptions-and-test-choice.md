# Assumptions and test choice

Read when choosing a significance test for group comparisons or relationships, or when checking whether a test's assumptions hold.

Summarized from K-Dense `scientific-agent-skills` `statistical-analysis` (MIT, pinned e4e38c1). No failure has been recorded yet, so this entry is ranked Needs a case.

- **Two independent means:** plan Welch's t-test (or Welch's ANOVA for several groups) from the start. Use the pooled Student or classic ANOVA version only with a reason to assume equal variances.
- **Paired data:** analyse the within-pair differences; check those differences, not the raw columns.
- **Repeated or clustered rows:** a plain test is wrong; model the dependence, for example with a mixed model.
- **Rank tests answer a different question:** Mann-Whitney and Kruskal-Wallis compare distributions or ranks, not medians as such. Wilcoxon signed-rank needs roughly symmetric paired differences.
- **Correlation:** Pearson for linear association, Spearman for monotone rank association. Pick by the question, not by a normality pretest.
- **Diagnostics are evidence, not proof:** a non-significant Shapiro-Wilk or Levene test does not show normality or equal variance. There is no universal n = 30 rule; skew, heavy tails, imbalance and dependence matter. Shapiro-Wilk p-values are unreliable for very large samples.
- **Regression:** inspect residuals. Robust (HC3) standard errors fix unequal variance only, not clustering, confounding or a wrong model.
- **Independence** comes from the study design, never from a test on the data.
