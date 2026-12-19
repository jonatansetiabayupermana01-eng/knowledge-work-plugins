# Should the application use a model?

Identify the action, who takes it, the cost of a mistake and the current rule. Define the smallest useful gain, latency and operating budget. If a deterministic rule fully specifies the right answer, keep it. If the user needs an experiment, include the rule as a comparator.

For example, a fixed reorder policy may trigger when inventory falls below a threshold. To evaluate demand prediction, replay both approaches at the same historical decision times. Use only information available at those times, account for lead time and compare stockouts and excess inventory under the same constraints. Flag periods where stockouts obscure actual demand.

Before recommending integration, check label coverage, data freshness and missing-value behavior. Describe an interface with input types, prediction time, versioned output and an explicit fallback for timeouts or missing inputs. State how to revert to the current rule and which metrics would trigger a review. Return the decision, supporting evidence and remaining unknowns. Keep a proposed rollout separate from implementation.
