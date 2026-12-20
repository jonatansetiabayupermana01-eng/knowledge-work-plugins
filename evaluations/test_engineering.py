"""Run with python3 evaluations/test_engineering.py. Requires jsonschema 4.18+.

Only JSON and Python syntax trees are read from the documentation. The Python
function exercised below is a fixed local copy, checked against the guide.
"""
import ast
import hashlib
import inspect
import json
from pathlib import Path
import re
import unittest

from jsonschema import Draft202012Validator

SKILLS = Path(__file__).resolve().parents[1] / "engineering" / "skills"


def example(path, language="json"):
    text = (SKILLS / path).read_text(encoding="utf-8")
    (block,) = re.findall(r"^```" + language + r"\n(.*?)^```", text, re.M | re.S)
    return json.loads(block) if language == "json" else ast.parse(block)


def cache_key(data: bytes, parser_version: str, options: dict) -> str:
    record = {
        "input_sha256": hashlib.sha256(data).hexdigest(),
        "parser_version": parser_version,
        "options": options,
        "schema": 1,
    }
    encoded = json.dumps(record, sort_keys=True, separators=(",", ":"), allow_nan=False)
    return hashlib.sha256(encoded.encode("utf-8")).hexdigest()


class EngineeringExamples(unittest.TestCase):
    def check_cases(self, schema, positive, negative):
        Draft202012Validator.check_schema(schema)
        validator = Draft202012Validator(schema)
        for cases, valid in ((positive, True), (negative, False)):
            for case in cases:
                with self.subTest(payload=case):
                    self.assertEqual(validator.is_valid(case), valid)

    def test_contract(self):
        self.check_cases(
            example("contract-first/knowledge-base/local-rules.md"),
            [{"total_cents": 0}, {"total_cents": 125, "source": "web"}],
            [{}, {"total_cents": None}, {"total_cents": "0"},
             {"total_cents": -1}, {"total_cents": 0.5}, {"total_cents": False}],
        )

    def test_mcp_tool(self):
        tool = example("mcp-server-patterns/knowledge-base/local-rules.md")
        self.assertEqual(tool["name"], "get_invoice")
        self.check_cases(
            tool["inputSchema"],
            [{"invoice_id": "Inv_45-AB"}, {"invoice_id": "x" * 64}],
            [{}, {"invoice_id": "ok", "team": "other"}] +
            [{"invoice_id": x} for x in (None, 3, "", " ", "i\n", "x" * 65)],
        )

    def test_api_page(self):
        page = example("api-design/knowledge-base/local-rules.md")
        self.assertEqual([x["id"] for x in page["items"]], ["o19", "o17"])
        self.assertTrue(page["next_cursor"])

    def test_cache(self):
        guide = example("system-design/references/content-hash-cache.md", "python")
        trusted = ast.parse(inspect.getsource(cache_key))
        self.assertEqual(ast.dump(guide.body[-1]), ast.dump(trusted.body[0]))
        opts = {"ocr": True, "lang": "id"}
        original = cache_key(b"document", "v1", opts)
        self.assertEqual(original, cache_key(b"document", "v1", dict(reversed(list(opts.items())))))
        self.assertNotEqual(original, cache_key(b"document!", "v1", opts))
        self.assertNotEqual(original, cache_key(b"document", "v2", opts))
        self.assertNotEqual(original, cache_key(b"document", "v1", {**opts, "ocr": False}))
        with self.assertRaises(ValueError):
            cache_key(b"document", "v1", {"threshold": float("nan")})


if __name__ == "__main__":
    unittest.main()
