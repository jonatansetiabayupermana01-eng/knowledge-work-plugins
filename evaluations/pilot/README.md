# Data pilot acceptance cases

[The case bank](cases.json) has three Indonesian prompts for each of seven Data skills. It contains expected facts and reviewer checks. No model measurements are included. The [scorer](score.py) is a local Python 3.10+ utility that reads completed human grades. It never runs prompts, makes provider calls or loads response files.

## Plan the comparison

1. Run the deterministic tests first. They cover cases such as CSV integrity, replay, malformed orders and chart labels. A passing script check does not establish model behavior.
2. Select only skills whose behavior changed. Compare the prior committed skill **A** with the built candidate **C**. Record both commit IDs. One repeat for one skill is six responses. All seven require 42 responses. Require a separate budget decision before using any model quota.
3. An optional **B** is the unmodified upstream guide at the locked revision, when an equivalent task exists. Skip B for the locally based validate-model. Keep exploratory B results separate from the A/C acceptance file. If B has the same name but materially different scope, document that mismatch.
4. Predeclare repeat IDs. Use the same model revision, input, context, tool permissions, retry limit and cache conditions within each pair. Use fresh sessions, alternate variant order and retain failures. A repeat adds a complete paired set for the selected skills.
5. Present only the exact `prompt` value to each session. Never include the expected checks in the prompt. For data-visualization, load the background guide explicitly in a test harness rather than relying on a slash command. Record the guide actually loaded. Keep the generated answer and artifacts in private storage.

## Grade the evidence

Blind the variant labels before grading. Evaluate every clause of the critical criterion as one binary check and every clause of the quality criterion as another. Allow equivalent wording and numerical representations. A missing, incorrect or unsupported required fact fails its criterion. A wrong skill route or a timeout fails both criteria. Use a reviewer-approved sandbox for inspecting generated chart code. Avoid executing untrusted answers.

Each response needs one object in a JSON array.

| Field | Requirement |
|---|---|
| id | Exact case ID from the bank |
| variant | A or C |
| repeat | Integer starting at 1 |
| model | Exact model revision |
| settings | Shared comparison identifier for the recorded conditions. Exclude variant-specific IDs |
| evidence | Private artifact reference and a short grading rationale |
| critical, quality | Boolean grades |
| input_tokens, output_tokens | Nonnegative integer counts from provider records, including retries. Avoid double-counting cached tokens |
| seconds, cost_usd | Nonnegative elapsed seconds and observed USD spend, including retries |

Omit unavailable measurements or use JSON null. A missing measurement makes that entire aggregate unknown. Never convert a subscription into an assumed per-run cost. The total token field measures recorded runs. Check the separate repository description-token budget independently.

## Run offline

From the marketplace root with a real, private grade file for one changed skill, run the following command.

```sh
python3 -I -B evaluations/pilot/score.py /path/to/grades.json --skill validate-model
```

Repeat `--skill` to select several skills. Omit it for all seven. Supply `--repeats N` for multiple preplanned rounds. Include exactly the selected cases and variants. Exit 2 indicates invalid or incomplete inputs. Exit 1 indicates at least one C critical failure or a quality loss on a paired case. Exit 0 means those checks passed on the selected cases only. Report scope, raw counts and unmeasured costs alongside the result. This small case bank can identify regressions but cannot establish general statistical equivalence.

Monthly CI may run the scorer unit tests with synthetic fixtures. Manual A/C grades are a separate release decision. Keep any ungraded pilot pending.
