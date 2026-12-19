---
name: writing-for-agents
description: Write or tighten instructions for an AI assistant in SKILL.md, AGENTS.md, or project guidance. Use for "rewrite this skill trigger," "shorten AGENTS.md," or a request for clearer completion checks. Leave whole-plugin packaging to create-cowork-plugin.
---

# Write instructions a fresh reader can follow

Read the surrounding guidance, identify the target runtime and name one representative task. Preserve explicit user constraints and project-specific facts. Treat examples in the source as examples.

1. Lead with when to use the guidance, the outcome and where to stop. For a skill, consult [Skill mechanics](SKILL-MECHANICS.md).
2. Put the normal path in execution order. Start each step with an action. Name its inputs, the expected result and the condition that changes the next step.
3. Keep essential requirements in the main document. Move uncommon cases to a relative link with a clear trigger. Prefer an authoritative file over copying settings that may change.
4. Replace vague instructions with observable checks. For example, change "make sure the export works" to "reopen the CSV and compare row count and column order with the selected records."
5. Read the draft with only the stated inputs. Walk one normal task and one missing-input case. Check every referenced path, fallback and completion claim. Label untested runtime behavior.

Return the revised instructions and a short note on any remaining dependency. Avoid adding tools, access or publication steps that the task does not need.
