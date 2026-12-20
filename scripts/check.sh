#!/usr/bin/env bash
# All repository checks, in the order MAINTENANCE.md lists them.
# Regenerates metadata/skill-audit.json. Exits non-zero on the first failure.
set -euo pipefail
cd "$(dirname "$0")/.."
python3 -I -B scripts/build.py --fetch
python3 -I -B scripts/audit.py --write >/dev/null
python3 -I -B evaluations/verify_knowledge.py
python3 -I -B evaluations/verify_data_source.py
python3 -I -B evaluations/check_data.py
python3 -I -B -m unittest discover -s evaluations -p 'test_*.py'
node --test design/skills/extract-design-md/tests/*.mjs
