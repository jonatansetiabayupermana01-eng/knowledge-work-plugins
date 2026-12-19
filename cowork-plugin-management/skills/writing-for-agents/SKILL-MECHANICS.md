# Skill mechanics

## Discovery

Use the host's documented invocation model. Match the skill name to its directory and give the description a concrete task, user wording and distinguishing outcome. For example, distinguish "draft questions for a supplier" from "interview me about my decision." Mention a neighboring workflow only when confusion is likely.

For an explicit-only action, check whether the host supports manual invocation and how it treats discovery settings. Never assume a manually invoked skill can be reached from another skill. Keep any required decision rule accessible in the current package.

## Scope

Give an independent task with its own user request a separate skill. Keep variants of the same task in a reference. Describe when to open each reference and ensure it ships in the plugin. An index may help a person choose an action but does not guarantee that the host can run it.

## Check

Parse the header as YAML. Check one direct prompt, one paraphrase and one adjacent request that should choose another skill. Distinguish the expected selection from a selection actually observed in the target host.
