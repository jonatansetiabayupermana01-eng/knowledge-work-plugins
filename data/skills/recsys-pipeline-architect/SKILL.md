---
name: recsys-pipeline-architect
description: Design or implement a top-K recommendation pipeline, feed or reranker around an existing scorer. Use for candidate retrieval, eligibility, ranking, diversity and selection. Exclude simple sorting questions, model training alone and independent audits.
---

# Recommendation pipelines

Identify the item, request context, cutoff, eligible population, K, objective and limits on latency and freshness. Reuse the project's language and data contracts. Document assumptions that affect which items appear.

## Trace the path of one request

| Stage | Decision and check |
|---|---|
| Retrieve | Combine authorized sources using stable item IDs. Track source, retrieval time, candidate counts and partial failures. |
| Enrich | Fetch only metadata needed for eligibility and ranking. Preserve the point-in-time view during replay. |
| Filter | Remove duplicates, expired and ineligible items. Exclude items with unresolved mandatory permissions. Apply cheap checks before expensive scoring. |
| Score | Define score direction and handling of missing or non-finite values. For multiple outcomes document units, calibration and trade-offs before applying weights. |
| Select | Rank with a deterministic tie-breaker. Apply diversity constraints and return at most K distinct eligible results. Never relax access rules to fill a list. |
| Record | Separate selection from actual exposure. Record permitted events once using an idempotency key. Specify retry and failure behavior for optional telemetry. |

Choose batch retrieval for reusable candidate pools, live scoring for fresh context or a hybrid when both matter. A score that depends on neighboring candidates needs the same candidate context for replay. Avoid caching a personalized score by item ID alone.

## Worked check

For K = 2, take A at 0.9, restricted B at 1.0, C at 0.9 and a duplicate A. With ascending ID as the tie-breaker, expect A then C. If C expires, return A alone unless an independently eligible fallback exists. Test a cold start, K = 0, missing metadata and a failed source.

## Validate and deliver

Return the stage contracts, fallback policy and a worked request. For implementation requests, include runnable checks in the project's stack. On historical replay compare retrieval recall and final ranking quality separately against the same eligible baseline. Specify K, the relevance definition, treatment of requests with no relevant items and averaging unit. Include coverage and latency when measured. Logged interactions reflect earlier exposure and cannot by themselves establish causal lift.

The six stages follow the pattern described by [mturac](https://github.com/mturac/recsys-pipeline-architect) and illustrated by [xAI's open-source ranking pipeline](https://github.com/xai-org/x-algorithm).
