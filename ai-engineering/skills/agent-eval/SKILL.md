---
name: agent-eval
description: Compare recorded agent, prompt or skill trials on matched tasks for correctness, cost, tokens, latency and consistency. Use existing results. Leave rubric design to eval-harness and training audits to validate-model.
---

# Compare recorded AI trials

Start with the decision and the smallest useful quality gain or acceptable loss. If the user only has an idea, deliver a trial design and a blank results table. Never infer measured performance from prompt length or launch agents to fill missing rows.

## Match runs

1. Require the task ID, input revision, variant, repeat ID and observed outcome. Check for duplicate keys. Identify timeouts, failed attempts and absent records separately.
2. Compare variants on matching tasks and repeats under the same grading rules. List unmatched records and report coverage of the intended test set. If missing runs may favor a variant, leave the ranking unresolved.
3. Record model version, budget, tool access, retries and cache conditions. For a skill comparison, attribute an effect to the skill only when other important conditions were controlled.

## Calculate and report

- Per task, divide successes by observed attempts including failures and timeouts. Compare paired rates, then average across tasks with equal weights unless the evaluation specifies a different population. Show wins, ties and losses. For uncertainty, resample independent tasks or task families together with their repeats.
- Report median elapsed time and spread with the timeout policy. Break out cold and warm caches, input, output and cached tokens. State whether retry overhead is included. Avoid double-counting nested calls.
- On matched attempts, divide total spend including failures by the number of successes. Report unmatched spend separately. Zero successes makes this undefined. Mark missing billing as unknown. If estimating, cite the price schedule and date.
- Show quality and resource use side by side. If no trade-off was specified, describe the choices without declaring a winner.

For example, four paired tasks with one attempt each yield 3 successes for A at $0.60 total and 2 for B at $0.50. A costs $0.20 per success and B costs $0.25. Four tasks offer limited evidence about future work.
