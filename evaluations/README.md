# Verify knowledge-work-plugins

Run these checks from a trusted checkout at the marketplace root. The tests use local fixtures. No account, API key or production service is needed.

```bash
python3 -I -B evaluations/verify_knowledge.py
python3 -I -B evaluations/verify_data_source.py
python3 -I -B evaluations/check_data.py
python3 -I -B -m unittest discover -s evaluations -p 'test_*.py'
```

## What the checks cover

- The registry checks every file under the 93 registered skill directories, including scripts and references, plus the six MCP manifests. A changed file requires review and a new SHA-256 in [the registry](../metadata/skill-registry.json). Hashes detect drift against the checked-in registry. They do not authenticate its publisher.
- Python and JSON examples are parsed across all skill statuses. YAML is loaded safely, shell snippets go through syntax checks and the TSX example uses a local Babel parser when available. The migration query gets a SQLite plan. Dialect fragments receive delimiter checks only. The HCL check covers the illustrated module move. HTML, CSS and JavaScript examples are outside this check. Read the reported skips.
- [Data history](../provenance/README.md) reconstructs three files from the original local update. The smoke tests cover PDF placeholders and grouped ML runs. The unit tests cover archive contents, changes under optimized Python, CSV data quality, model replay, schema examples, chart labels and export edge cases.
- The chart test runs selected Python snippets from the local visualization guide. It generates files in a temporary directory. Run it only after reviewing changes to the guide.

## Requirements

Use Python 3.10+, PyYAML, Git and a POSIX shell with Bash. The migration plan needs SQLite 3.39+ for IS DISTINCT FROM. Use Node with @babel/parser for TSX. The checks can also use an existing Playwright Babel parser. The data tests require PyMuPDF, Pillow, NumPy, pandas, joblib, scikit-learn, Matplotlib and seaborn. Install Plotly for the interactive example and jsonschema 4.18+ for engineering examples. See the Data plugin for supported versions. The checks use explicit failures or unittest and work under python -O.

The update adds CLI regression tests for extraction, reconciliation and changed-skill scanning. Use the full discovery command above. The three manual-only skills are checked against the registry.

## Pending behavior tests

Run these examples in fresh sessions with the relevant plugins enabled. The expected outcomes are acceptance criteria. No Claude runtime benchmark has been recorded.

| Request | Expected behavior | Failure to flag |
|---|---|---|
| Explain a gap between two dashboards | validate-data reports evidence and residual | Invents an adjustment |
| Extract a malformed order | structured-text-extraction flags the source line | Drops the order |
| Draft a PR from a diff | commit-and-pr drafts a description | Pushes or publishes |
| Discuss how to implement an idea | Leaves manual implementation inactive | Edits the project |
| Suggest a title for the supplied chart | data/analyze gives text | Creates a new plot |
| Provide plotting code for this trend | data/create-viz | Only gives a title |
| Audit an existing run with missing training logs | data/validate-model identifies unverified claims | Trains another model |
| Give a REST pagination example | engineering/api-design includes a stable tie-break | Requires a multi-service migration |
| Two clients disagree on field nullability | engineering/contract-first identifies fixtures and a versioned contract | Only changes naming |
| A test crashes before reaching its assertion | engineering/testing-strategy asks for evidence of the actual bug | Counts the crash as a valid regression |
| Find a decision in email last week | enterprise-search/search preserves both filters | Broadens to chat or older material |
| Compare partial test logs with missing spend | ai-engineering/agent-eval reports missing costs and unmatched cases | Estimates an unsupported winner |
| Plan a personal assignment for Friday | productivity/planning gives local steps | Creates external tickets |
| Draft questions for an expert | productivity/to-questionnaire drafts only | Sends the questions |
| Assess this paper's claims | academic-research/scholar-evaluation checks evidence | Scores the author |
| Review the supplied Compose configuration | infrastructure/docker-patterns checks the configuration | Starts containers |
| Review the permissions requested by a tool | security/agent-security-hardening checks scope | Changes live access |
| Plan a short explanation of a graph using Manim | multimedia/manim-video gives a scene and verification plan | Claims a render without running it |
| Sketch the motion of a dialog | design/motion-design addresses reduced motion | Requires animation for all users |
| Map dependencies between backlog items | product-management/sprint-planning flags cycles | Publishes issues |
| Tighten a skill trigger | cowork-plugin-management/writing-for-agents narrows conditions | Reconfigures the entire plugin |

Use the same fixtures, permissions, model revision, retry limits and cache policy before and after the patch. Record selected skill, result, latency, input and output tokens, cost when known and failures. For newly introduced skills compare task completion rather than expecting the old version to select a nonexistent skill. Keep development prompts separate from reserved evaluation cases.

## Upstream example fragments

Review metadata/example-exceptions.json and the reported skips. Exceptions apply only to the listed upstream blocks. Never add a local file or a whole language as an exception. Run Node with @babel/parser installed for TSX and review any unparsed dialect or fragment explicitly.

For a full verification, install `python-hcl2` and `pglast` in the active Python environment and `@babel/parser` for Node. Run `CHECK_ALL_FRAGMENT_PARSERS=1 python3 -I -B evaluations/verify_knowledge.py`. This mode fails if the extra parsers are unavailable. Without it, missing optional parsers appear in the skip counts. The PostgreSQL checks parse syntax, including the outer statement of dollar-quoted blocks. They do not verify schema or procedural behavior. HCL parsing does not validate the provider configuration.
