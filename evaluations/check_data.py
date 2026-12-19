"""Smoke tests for export and ML evidence using temporary local fixtures."""
from pathlib import Path
import os
import subprocess
import sys
import tempfile

import pymupdf

root = Path(__file__).resolve().parents[1] / "data/skills"


def run(script, args, success=True, expected=None):
    result = subprocess.run(
        [sys.executable, '-I', '-B', str(root / script), *args],
        text=True, capture_output=True, cwd=t,
        env={**os.environ, 'OPENBLAS_NUM_THREADS':'1', 'OMP_NUM_THREADS':'1'},
    )
    output = result.stdout + result.stderr
    if (result.returncode == 0) != success or (expected and expected.lower() not in output.lower()):
        raise RuntimeError(f"{script} returned {result.returncode}: {output[:1200]}")
    print('PASS', script, *args)


with tempfile.TemporaryDirectory() as directory:
    t = Path(directory)
    check = 'data-visualization/scripts/check_export.py'
    for marker in ('clean', 'keywords', 'legacy'):
        path = marker + '.pdf'
        with pymupdf.open() as doc:
            page = doc.new_page()
            page.insert_text((40, 90), 'Summary 123')
            doc.set_metadata({'title':'test', 'keywords':'DataStatus=empty' if marker=='keywords' else ''})
            if marker == 'legacy':
                ref = int(doc.xref_get_key(-1,'Info')[1].split()[0])
                doc.xref_set_key(ref,'DataStatus','(empty)')
            doc.save(t / path)
        run(check, [path, '--expect', 'Summary 123'], marker=='clean',
            None if marker=='clean' else 'No-data placeholder')
        if marker != 'clean':
            run(check, [path, '--allow-empty'])

    for task in ('classification', 'regression'):
        rows = [f'{i//4},{i},{i%3},{i%2 if task=="classification" else 2*i+1}' for i in range(96)]
        csv = 'id,x,z,y\n' + '\n'.join(rows) + '\n'
        (t / 'demo.csv').write_text(csv)
        run('machine-learning/scripts/compare.py',
            ['demo.csv','--target','y','--task',task,'--features','x','z','--group','id','--folds','4','--out',task])
        replay = 'validate-model/scripts/replay.py'
        evidence = task + '/evidence.json'
        run(replay, ['demo.csv', evidence])
        (t / 'bad.csv').write_text(csv.replace('0,0,0,', '0,9,0,', 1))
        run(replay, ['bad.csv', evidence], False, 'Source CSV hash mismatch')
