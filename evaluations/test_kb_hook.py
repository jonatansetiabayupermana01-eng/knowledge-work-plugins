"""The knowledge-base hook in each plugin, and the knowledge-base layout it reads."""
import json
import subprocess
import sys
import unittest
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
KB = ROOT / 'scripts' / 'kb'
sys.path.insert(0, str(KB))
import check_kb  # noqa: E402
import inject_rules  # noqa: E402

SKILLS = sorted(p.parent for p in ROOT.glob('*/skills/*/knowledge-base'))
PLUGINS = sorted({s.parents[1].name for s in SKILLS})


class KnowledgeBaseHook(unittest.TestCase):
    def test_layout_passes_checker(self):
        files, kbs = check_kb.collect([str(s) for s in SKILLS])
        self.assertTrue(files)
        for f in files:
            with self.subTest(file=f.relative_to(ROOT).as_posix()):
                self.assertEqual(check_kb.check_file(f), [])
        for kb in kbs:
            self.assertEqual(check_kb.check_budget(kb), [], kb)

    def test_each_plugin_ships_the_hook(self):
        script = (KB / 'inject_rules.py').read_bytes()
        for plugin in PLUGINS:
            with self.subTest(plugin=plugin):
                hooks = ROOT / plugin / 'hooks'
                self.assertEqual((hooks / 'inject_rules.py').read_bytes(), script)
                config = json.loads((hooks / 'hooks.json').read_text())
                commands = [h['command'] for event in ('PreToolUse', 'UserPromptExpansion')
                            for group in config['hooks'][event] for h in group['hooks']]
                self.assertEqual(len(commands), 2)
                for command in commands:
                    self.assertIn('--plugin-name ' + plugin, command)
                    self.assertIn('${CLAUDE_PLUGIN_ROOT}/hooks/inject_rules.py', command)
                self.assertEqual(config['hooks']['PreToolUse'][0]['matcher'], 'Skill')

    def run_hook(self, plugin, skill, name=None):
        event = {'hook_event_name': 'PreToolUse', 'tool_name': 'Skill',
                 'tool_input': {'skill': name or f'{plugin}:{skill}'}}
        out = subprocess.run(
            [sys.executable, '-I', '-B', str(ROOT / plugin / 'hooks/inject_rules.py'),
             '--skills-root', str(ROOT / plugin / 'skills'), '--plugin-name', plugin],
            input=json.dumps(event), capture_output=True, text=True, check=True).stdout
        return json.loads(out)['hookSpecificOutput']['additionalContext'] if out else None

    def test_rules_reach_the_model(self):
        text = self.run_hook('data', 'pytorch-patterns')
        self.assertIn('upstream skills never ship a knowledge-base/ folder', text)
        self.assertIn('replaces upstream line: "return total_loss / len(dataloader), correct / total"', text)
        self.assertIn('knowledge-base/my-reference/cpu-step.md: Read when', text)

    def test_silent_for_skill_without_knowledge_base(self):
        self.assertIsNone(self.run_hook('data', 'sql-queries'))

    def test_skills_with_a_knowledge_base_have_unique_short_names(self):
        # The hook serves short names, so a same-named skill in another plugin would get these rules.
        for skill in SKILLS:
            with self.subTest(skill=skill.relative_to(ROOT).as_posix()):
                twins = [p.parents[2].name for p in ROOT.glob(f'*/skills/{skill.name}/SKILL.md')
                         if p.parent != skill]
                self.assertEqual(twins, [], f'rename one of them, for example to {skill.parents[1].name}-{skill.name}')

    def test_short_skill_name(self):
        # Claude may invoke a plugin skill by its short name; the real test on 2026-12-22 saw it.
        self.assertIn('replaces upstream line', self.run_hook('data', None, 'pytorch-patterns'))
        self.assertIsNone(self.run_hook('data', None, 'design:pytorch-patterns'))


if __name__ == '__main__':
    unittest.main()
