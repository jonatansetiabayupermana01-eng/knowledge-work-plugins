"""Reproduce managed files with git's three-way merge in an isolated index."""
import argparse
from pathlib import Path
import re
import sys
import subprocess
import tempfile

sys.path.insert(0, str(Path(__file__).resolve().parent))
from audit import ROOT, META, REG, LOCK, load, require, sha, sources, safe


def git(root, *args, data=None, allowed=(0,)):
    proc = subprocess.run(['git', *args], cwd=root, input=data, capture_output=True)
    require(proc.returncode in allowed, proc.stderr.decode(errors='replace') or args)
    return proc.stdout


def put(root, rel, content):
    target = root / rel
    target.parent.mkdir(exist_ok=True, parents=True)
    target.write_bytes(content)


def difference(path, base, result):
    if base == result:
        return b''
    with tempfile.TemporaryDirectory() as tmp:
        for prefix, data in [('a/', base), ('b/', result)]:
            put(Path(tmp), prefix+path, data)
        return git(tmp, 'diff', '--no-index', '--no-prefix', '--no-color', '--full-index',
                   '--no-ext-diff', '--no-textconv', 'a/'+path, 'b/'+path, allowed=(1,))


def merge(path, old, new, patch):
    if not patch:
        return new
    require(patch.startswith(f'diff --git a/{path} b/{path}\n'.encode()) and
            b'\ndiff --git ' not in patch, 'Unexpected patch target '+path)
    with tempfile.TemporaryDirectory() as temp:
        root = Path(temp)
        git(root, 'init', '-q', '--object-format=sha1')
        git(root, 'hash-object', '-w', '--stdin', data=old)
        put(root, path, new)
        git(root, 'add', '-f', '--', path)
        git(root, 'apply', '--3way', '--index', '--whitespace=nowarn', '--include='+path, data=patch)
        require(not git(root,'ls-files','-u'), 'Conflict in '+path)
        return (root/path).read_bytes()


def rules():
    result = {}
    for file in sorted((META/'integrations').glob('*.json')):
        for key, value in load(file).items():
            require(key.startswith(file.stem+'/') and key not in result, key)
            result[key] = value
    return result


def patchfile(key, name):
    require(re.fullmatch('[a-z0-9-]+/[a-z0-9-]+',key), key)
    return safe(ROOT/'patches'/key/(name+'.patch'))


def verify(raw, restore=False):
    lock = load(LOCK)
    policy = rules()
    registry = {row['skill']:row for row in load(REG)['skills']}
    require(policy.keys() <= registry.keys(), 'Extra rule')
    writes = {}
    expected = set()
    count = 0
    for key, row in registry.items():
        folder = (ROOT/row['path']).parent
        mapping = policy.get(key, {}).get('managed', {})
        require(mapping.keys() <= row['files'].keys(), key)
        for aux, source in policy.get(key, {}).get('auxiliary', {}).items():
            target = safe(ROOT / aux)
            require(target.resolve().is_relative_to(ROOT / key.split('/')[0] / 'docs')
                    and source in lock['skills'][key], aux)
            if restore and (not target.is_file() or target.read_bytes() != raw[source]):
                writes[target] = raw[source]
            else:
                require(target.is_file() and target.read_bytes() == raw[source], aux)
            count += 1
        for name, digest in row['files'].items():
            path = safe(folder/name)
            rel = str(path.relative_to(ROOT))
            require(path.is_relative_to(folder) and '..' not in path.parts, rel)
            if name in mapping:
                source = mapping[name]
                require(source in lock['skills'][key], source)
                patch = patchfile(key, name)
                delta = patch.read_bytes() if patch.exists() else b''
                if delta:
                    expected.add(patch)
                data = merge(rel, raw[source], raw[source], delta)
                require(sha(data)==digest, 'Stale patch or source '+rel)
                count += 1
                if restore and (not path.exists() or path.read_bytes()!=data):
                    writes[path] = data
                    continue
            require(path.is_file() and sha(path.read_bytes())==digest, 'Local drift '+rel)
    require(expected==set((ROOT/'patches').rglob('*.patch')), 'Unused patch')
    for path, data in writes.items():
        put(ROOT,path,data)
    print(f'{len(policy)} rules, {count} managed files, {len(expected)} patches, {len(writes)} restored.')


if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--fetch',action='store_true')
    parser.add_argument('--restore',action='store_true',help='Overwrite managed files with the pinned build')
    args=parser.parse_args()
    verify(sources(load(LOCK),args.fetch),args.restore)
