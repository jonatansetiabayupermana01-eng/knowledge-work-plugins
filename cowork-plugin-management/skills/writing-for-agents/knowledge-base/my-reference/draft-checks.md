# Checking a draft before handing it over

Read when a draft is written and needs checking, or when the document is a skill package.

Carried over from the fork's own version of this skill (used until 2026-12-20). No failure has been recorded yet, so each entry is ranked Needs a case.

## Dry-run the draft as a fresh reader

**Type:** rule

**Rule:** Read the revised document with only the inputs it states, walk one normal task and one case with a missing input, and check every path, fallback and completion claim it makes. Keep the user's explicit constraints and project facts, add no tools, access or publishing steps the task does not need, and label runtime behavior you did not test.

**Reason:** SKILL.md > Pruning settles no-ops "by running the document" but gives no procedure, and a rewrite that reads well can still drop a constraint or point at a missing file.

**Trigger case:** none yet.

**Evidence:** none yet.

## Check a skill package

**Type:** rule

**Rule:** Match the skill name to its folder, parse the header as YAML, and make sure every referenced file ships with the plugin. Try one direct prompt, one paraphrase and one nearby request that should go to another skill, and report the selection you expect apart from any selection you saw in the target host.

**Reason:** SKILL-MECHANICS.md > Invocation covers the description and invocation choice but not checking that the package loads and routes as intended.

**Trigger case:** none yet.

**Evidence:** none yet.
