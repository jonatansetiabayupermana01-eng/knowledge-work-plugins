---
name: benchmark
description: Measure web page performance, HTTP latency or build and test duration before and after a change. Use for "did this change slow down the page?" or "compare cold and warm builds". Return timings and a reproducible comparison. Excludes agent and model evaluation.
---

# Measure a performance change

Choose a user-visible operation and a primary metric before measuring. Record a baseline revision, candidate revision, input size, environment, cache state and acceptance threshold. Confirm both versions produce equivalent output. Use an authorized test target and a bounded workload.

| Target | Record | Check |
|---|---|---|
| Page | Browser, viewport, interaction, network settings, LCP, CLS and transfer size | Measure actual interactions when reporting INP. Keep lab and field measurements separate. |
| API | Endpoint, request mix, payload size, concurrency, latency distribution and failure counts | Include error and timeout rates. Report the denominator for successful-request percentiles. |
| Build or tests | Exact command, toolchain, test count and elapsed time | Compare clean runs separately from incremental or cached runs. |

Run warm-ups consistently and alternate baseline and candidate trials where practical. Keep raw observations. Report a median and spread for repeated runs. Avoid interpreting tail percentiles from a handful of requests. When execution is blocked, give the procedure and specify missing inputs.

## Example interpretation

For build times of 12, 13, 11 seconds before and 10, 9, 11 after, the median falls from 12 to 10 seconds. The change is −2 seconds or −16.7% relative to baseline. Three observations per version give limited evidence of repeatability. For a zero baseline, report only the absolute change.

Return a table of metric, units, sample counts, before, after, delta, agreed limit and verdict. Explain trade-offs such as lower latency alongside a higher error rate. Include commands and environment details needed to reproduce the result.
