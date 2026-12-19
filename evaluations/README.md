# Verification for the knowledge edition

Run from the directory containing the marketplace. The checks are local and create temporary synthetic data. No LLM, external service or API key is used.

```bash
python3 evaluations/verify_knowledge.py
python3 evaluations/check_data.py
```

The first command needs Python 3.10+ and PyYAML. It verifies the twelve plugins in the edition registry, local references and hashes. Update the affected hashes and provenance when changing a skill. The second also needs PyMuPDF, scikit-learn, joblib, NumPy and pandas. Use the supported versions in the Data plugin. Run without Python optimization so assertions are enabled.

## Recorded local checks

- All 86 skill headers and registry entries matched, 67 local links resolved, and eight Python or JSON examples in the new skills passed syntax checks.
- Five PDF checks passed. One ordinary document was accepted. Both empty-document markers were rejected by default and accepted with the explicit override.
- Six ML checks passed. Synthetic grouped classification and regression produced evidence, replay succeeded and each changed CSV was rejected.
- Additional spot checks covered a synthetic FFmpeg cut and frame sampling on a dummy Blender rig. These are manual checks outside the two scripts.

## Pending behavior tests

Run these examples in fresh sessions with the relevant plugins enabled. The expected outcomes are acceptance criteria. No Claude runtime benchmark has been recorded.

| Request | Expected behavior | Failure to flag |
|---|---|---|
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
