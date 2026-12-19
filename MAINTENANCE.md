# Maintaining knowledge-work-plugins

## What is installed

Commit the built SKILL.md and its references, extensions and scripts. Installation reads the plugin directories directly. The source cache stays outside Git. Changes to managed guides must include their regenerated patches. Never install a folder from the cache.

The inventory covers the 12 plugins in [the registry](metadata/skill-registry.json). Other marketplace entries and the orchestrator stay outside this process. The [audit](metadata/skill-audit.json) compares every registered guide and its files with the [locked sources](metadata/upstream-lock.json). The first source is the comparison baseline. Additional sources record contributions, including guidance used indirectly. The historical registry status describes the fork release, while the audit measures the actual differences. A change in a script counts even if the guide is identical.

## Data pilot

| Guide | Update from | Keep here |
|---|---|---|
| analyze | Anthropic | Metric definitions, uncertainty, requested format and writing examples |
| create-viz | Anthropic | User currency, chart routing, delivery and export checks |
| data-visualization | Anthropic | Chart exceptions, accessible labels, storytelling, plotting recipes and PDF verification |
| machine-learning | ECC mle-workflow as the complete engineering reference | Local entry point based on the fork, training boundaries, model choices, splits and comparison script |
| validate-model | Fork guide plus selected ECC audit concepts | Independent evidence review, test reuse, serving parity and replay |
| pytorch-patterns | ECC reference | Local tensor and loss contracts, CPU check and routing |
| structured-text-extraction | ECC reference | Local privacy, schema checks and order parser |

The full ECC documents are available on demand. Use the local entry point first. Its required constraints apply even if no extension is loaded. In particular, keep final test data out of tuning. The comparison base for machine-learning is the original fork entry point. The source of the engineering workflow is ECC. This distinction keeps ECC changes out of the local routing patch. The three reference copies retain ECC's original text. Treat their example commands as illustrative.

## Reproduce

Use Python 3.11+, Git 2.39+, Node 20+ and the dependencies in [evaluations](evaluations/README.md). Run from the root.

```sh
python3 -I -B scripts/build.py --fetch
python3 -I -B scripts/audit.py
python3 -I -B evaluations/verify_knowledge.py
python3 -I -B evaluations/verify_data_source.py
python3 -I -B evaluations/check_data.py
python3 -I -B -m unittest discover -s evaluations
```

Set SKILL_CACHE to reuse a verified directory offline. Fetch checks each SHA-256, including the legacy Anthropic tokenizer. The cache defaults to ~/.cache/knowledge-work-plugins. A corrupt file fails verification. Remove only that cache entry before fetching again. To reconstruct managed outputs in a disposable checkout use build.py --restore. This overwrites managed outputs. The default is read-only.

The frozen baseline uses NFKC and the pinned legacy tokenizer on each description separately. Compare all descriptions and the subset allowing model invocation. Neither sum may grow. This is a consistent proxy for comparisons, not a billable Claude count. The guide total includes frontmatter and excludes optional files. Review descriptions above 100 tokens and lexical pairs at Jaccard 0.25 or higher. Vocabulary overlap alone cannot establish a routing error.

## Release gate

Run [paired prompt checks](evaluations/pilot/README.md) manually for changed skills, recording evidence before promotion. The seven pilot skills have three scenarios each. Use the previous release and the candidate, optionally an equivalent upstream version. Do not promote when evidence is missing or any required check regresses. No model is called from CI. Compare exact Git artifacts and keep usage records private.
