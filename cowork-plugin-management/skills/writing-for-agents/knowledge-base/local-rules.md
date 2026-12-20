# Local rules: writing-for-agents

This file keeps the fork's own version of this skill, used until 2026-12-20. SKILL.md now carries the upstream text from Matt Pocock (MIT). These rules add to that text. Where the two differ, follow these rules.

## Write instructions a fresh reader can follow

Read the surrounding guidance, identify the target runtime and name one representative task. Preserve explicit user constraints and project-specific facts. Treat examples in the source as examples.

1. Lead with when to use the guidance, the outcome and where to stop. For a skill, consult [Skill mechanics](#skill-mechanics) below.
2. Put the normal path in execution order. Start each step with an action. Name its inputs, the expected result and the condition that changes the next step.
3. Keep essential requirements in the main document. Move uncommon cases to a relative link with a clear trigger. Prefer an authoritative file over copying settings that may change.
4. Replace vague instructions with observable checks. For example, change "make sure the export works" to "reopen the CSV and compare row count and column order with the selected records."
5. Read the draft with only the stated inputs. Walk one normal task and one missing-input case. Check every referenced path, fallback and completion claim. Label untested runtime behavior.

Return the revised instructions and a short note on any remaining dependency. Avoid adding tools, access or publication steps that the task does not need.

## Skill mechanics

### Discovery

Use the host's documented invocation model. Match the skill name to its directory and give the description a concrete task, user wording and distinguishing outcome. For example, distinguish "draft questions for a supplier" from "interview me about my decision." Mention a neighboring workflow only when confusion is likely.

For an explicit-only action, check whether the host supports manual invocation and how it treats discovery settings. Never assume a manually invoked skill can be reached from another skill. Keep any required decision rule accessible in the current package.

### Scope

Give an independent task with its own user request a separate skill. Keep variants of the same task in a reference. Describe when to open each reference and ensure it ships in the plugin. An index may help a person choose an action but does not guarantee that the host can run it.

### Check

Parse the header as YAML. Check one direct prompt, one paraphrase and one adjacent request that should choose another skill. Distinguish the expected selection from a selection actually observed in the target host.