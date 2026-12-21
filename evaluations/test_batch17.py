"""Negative controls for registered fragments, even after updating file hashes."""
import hashlib,json,shutil,subprocess,sys,tempfile,unittest
from pathlib import Path
class Fragments(unittest.TestCase):
    def test_rehashed_mutations(self):
        root=Path(__file__).resolve().parents[1]
        with tempfile.TemporaryDirectory() as tmp:
            other=Path(tmp)/'candidate'
            regpath='metadata/skill-registry.json'
            reg=json.loads((root/regpath).read_text())
            for name in [*reg['scope'],'metadata','.claude-plugin']:
                shutil.copytree(root/name,other/name)
            check=other/'evaluations/verify_knowledge.py'
            check.parent.mkdir()
            shutil.copyfile(root/'evaluations/verify_knowledge.py',check)
            entry=next(r for r in reg['skills'] if r['skill']=='engineering/api-design')
            for name,mutate,marker in [
                ('SKILL.md',lambda t:t.replace('"data": [...],','"data": [what],'),'JSONDecodeError'),
                ('knowledge-base/my-reference/pagination.md',lambda t:t+'\n```python\nif :\n```\n','SyntaxError'),
                ('SKILL.md',lambda t:t+'\n[link](missing-test.md)\n','missing-test.md'),
                ('SKILL.md',lambda t:t.replace('"data": [...],','"data": [],'),'Stale fragment exception'),
            ]:
                with self.subTest(marker=marker):
                    target=(other/entry['path']).parent/name
                    orig=target.read_text()
                    try:
                        data=mutate(orig)
                        self.assertNotEqual(orig,data)
                        target.write_text(data)
                        revised=json.loads((root/regpath).read_text())
                        row=next(r for r in revised['skills'] if r['skill']==entry['skill'])
                        row['files'][name]=hashlib.sha256(data.encode()).hexdigest()
                        row['sha256']=row['files']['SKILL.md']
                        (other/regpath).write_text(json.dumps(revised))
                        cp=subprocess.run([sys.executable,'-I','-O','-B',check],capture_output=True,text=True)
                        self.assertNotEqual(cp.returncode,0)
                        self.assertIn(marker,cp.stderr)
                    finally:
                        target.write_text(orig)
    def test_prototype_boundaries(self):
        folder=Path(__file__).resolve().parents[1]/'engineering/skills/prototype'
        rules=(folder/'SKILL.md').read_text()+(folder/'knowledge-base/my-reference/order-walkthrough.md').read_text()
        for phrase in ['external writes','Pay → Cancel','Pay → Dispatch → Cancel','Cancel → Cancel']:
            self.assertIn(phrase,rules)
        for name in ['UI.md','LOGIC.md']:
            self.assertFalse((folder/'knowledge-base'/name).exists())

    def test_scope_of_exceptions(self):
        repo=Path(__file__).resolve().parents[1]
        pinned=json.loads((repo/'metadata/example-exceptions.json').read_text())
        for path, rows in pinned.items():
            self.assertNotIn('/knowledge-base/',path)
            for digest, note in rows.items():
                self.assertRegex(digest, '^[0-9a-f]{64}$')
                self.assertTrue(note['reason'].strip())
                self.assertTrue(note['source'].startswith(('affaan-m/ECC/', 'mattpocock/skills/')))
        self.assertFalse(any(path.endswith('local-rules.md') for path in pinned))


if __name__=='__main__':unittest.main()
