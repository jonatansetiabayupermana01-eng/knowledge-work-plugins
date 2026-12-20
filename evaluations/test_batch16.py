"""Exercise the actual data rule tests with missing and damaged guidance."""
from pathlib import Path
import sys, importlib.util, tempfile, shutil, unittest
from unittest.mock import patch

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'scripts'))
spec=importlib.util.spec_from_file_location('build_tests',ROOT/'evaluations/test_build.py')
tests=importlib.util.module_from_spec(spec)
spec.loader.exec_module(tests)


class LocalRules(unittest.TestCase):
    def test_loss_and_review(self):
        path=ROOT/'data/skills/pytorch-patterns/knowledge-base/local-rules.md'
        text=path.read_text()
        for term in ['loss denominator','1.4','2.0','overrides','finite gradients','logits directly']:
            self.assertIn(term,text)
        batches=[[1,1,1,1],[3]]
        self.assertEqual(sum(map(sum,batches))/sum(map(len,batches)),1.4)
        self.assertEqual(sum(sum(b)/len(b) for b in batches)/len(batches),2.0)
        extraction=(ROOT/'data/skills/structured-text-extraction/knowledge-base/local-rules.md').read_text()
        for term in ['Review ambiguous records','redacted excerpts']:
            self.assertIn(term,extraction)

    def test_missing_rule_still_rejected(self):
        cls=next(c for c in vars(tests).values() if isinstance(c,type) and hasattr(c,'test_non_optional_rules'))
        check=cls('test_non_optional_rules').test_non_optional_rules
        with tempfile.TemporaryDirectory() as tmp, patch.object(tests,'ROOT',Path(tmp)):
            work=Path(tmp)/'data'
            shutil.copytree(ROOT/'data',work)
            check()
            for slug,terms in [('pytorch-patterns',['finite gradients','logits directly','loss denominator']),
                               ('structured-text-extraction',['redacted excerpts','Review ambiguous records'])]:
                folder=work/'skills'/slug
                for term in terms:
                    with self.subTest(term=term):
                        saved={p:p.read_text() for p in [folder/'SKILL.md',folder/'knowledge-base/local-rules.md']}
                        for p,text in saved.items():
                            p.write_text(text.replace(term,'removed'))
                        with self.assertRaises(AssertionError):
                            check()
                        for p,text in saved.items():
                            p.write_text(text)
