# Matching recorded runs before comparing

Read when comparing recorded runs, or when no runs exist yet.

Carried over from the fork's own version of this skill (used until 2026-12-20). No failure has been recorded yet, so each entry is ranked Needs a case.

## Compare only matched runs

**Type:** rule

**Rule:** Require task ID, input revision, variant, repeat ID and outcome for every record; check for duplicate keys and count timeouts, failed attempts and missing records separately. Compare variants only on matching tasks and repeats under the same grading, list unmatched records, and leave the ranking open if missing runs could favor one variant.

**Reason:** SKILL.md > 3. Compare Results shows a table per agent but does not check that the agents ran the same tasks.

**Trigger case:** none yet.

**Evidence:** none yet.

## No results without runs

**Type:** rule

**Rule:** If the user has only an idea, deliver a trial design and an empty results table. Never infer performance from prompt length or start agents to fill missing rows. Record model version, budget, tool access, retries and cache conditions, and credit an effect to a skill only when the other conditions were held fixed.

**Reason:** SKILL.md > 2. Run Agents runs agents as part of the workflow, which spends the user's quota when they only asked for a comparison of records.

**Trigger case:** none yet.

**Evidence:** none yet.
