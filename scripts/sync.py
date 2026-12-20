"""Refresh auto-sync skills to the newest upstream commit.

Auto-sync skills are the ones whose rule in metadata/integrations uses mode
"copy" or "patch". For each managed file the upstream file at HEAD replaces
the pinned one, and the stored patch (if any) is re-applied with a three-way
merge. A skill whose patch conflicts, whose source file disappeared, or whose
source is shared with a skill that is not synced, is left unchanged.

With --check, the command runs after the changes are written and a skill is
kept only if it passes. Skills that fail are reset with git, so the checkout
must be clean when the script starts. The script never commits or pushes.
A Markdown summary goes to --report.
"""
import argparse
import re
import subprocess
import sys
import tempfile
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from audit import ROOT, REG, LOCK, CACHE, load, dump, sha, sources, split, origin, require
from build import difference, merge, patchfile, rules as load_rules

AUTO = ('copy', 'patch')


def run(*args, cwd=ROOT):
    proc = subprocess.run(args, cwd=cwd, capture_output=True)
    require(proc.returncode == 0, proc.stderr.decode(errors='replace') or args)
    return proc.stdout


class Upstream:
    """Shallow fetch of each upstream HEAD into a scratch repository."""

    def __init__(self, scratch):
        self.scratch = Path(scratch)
        self.heads = {}

    def head(self, repo):
        if repo not in self.heads:
            path = self.scratch / repo.replace('/', '__')
            path.mkdir(parents=True)
            run('git', 'init', '-q', cwd=path)
            run('git', 'fetch', '-q', '--depth', '1', '--no-tags',
                f'https://github.com/{repo}', 'HEAD', cwd=path)
            self.heads[repo] = (path, run('git', 'rev-parse', 'FETCH_HEAD', cwd=path).decode().strip())
        return self.heads[repo][1]

    def read(self, repo, rel):
        path, commit = self.heads[repo]
        proc = subprocess.run(['git', 'cat-file', 'blob', f'{commit}:{rel}'], cwd=path, capture_output=True)
        return proc.stdout if proc.returncode == 0 else None

    def listing(self, repo, folder):
        path, commit = self.heads[repo]
        out = subprocess.run(['git', 'ls-tree', '-r', '--name-only', commit, '--', folder + '/'],
                             cwd=path, capture_output=True).stdout.decode()
        return {line[len(folder) + 1:] for line in out.splitlines() if line}


def plan(lock, raw, policy, registry, upstream):
    """Return candidates (skill -> change), skipped (skill -> reason) and notes."""
    users = {}
    for skill, keys in lock['skills'].items():
        for key in keys:
            users.setdefault(key, set()).add(skill)
    auto = {k for k, v in policy.items() if v.get('mode') in AUTO}
    candidates, skipped, notes = {}, {}, {}
    for skill in sorted(auto):
        managed = policy[skill]['managed']
        folder = (ROOT / registry[skill]['path']).parent
        files, patches, new_sources, reason = {}, {}, {}, None
        for name, key in sorted(managed.items()):
            repo, rel = split(key)
            head = upstream.head(repo)
            if origin(lock, key).split('/')[2] == head:
                continue
            new = upstream.read(repo, rel)
            if new is None:
                reason = f'{name}: removed upstream'
                break
            if new == raw[key]:
                new_sources[key] = new
                continue
            shared = users[key] - auto
            if shared:
                reason = f'{name}: source also used by {", ".join(sorted(shared))}'
                break
            path = (folder / name).relative_to(ROOT).as_posix()
            stored = patchfile(skill, name)
            delta = stored.read_bytes() if stored.exists() else b''
            try:
                result = merge(path, raw[key], new, delta)
            except ValueError:
                reason = f'{name}: local patch conflicts with upstream'
                break
            files[path] = result
            patches[stored] = difference(path, new, result)
            new_sources[key] = new
        if reason:
            skipped[skill] = reason
            continue
        repo, rel = split(lock['skills'][skill][0])
        extra = upstream.listing(repo, rel.rsplit('/', 1)[0]) - set(managed) - set(registry[skill]['files'])
        if extra:
            notes[skill] = 'new upstream files not copied: ' + ', '.join(sorted(extra))
        if new_sources:
            candidates[skill] = dict(files=files, patches=patches, sources=new_sources)
    return candidates, skipped, notes


def apply(chosen, upstream):
    """Write files, patches, lock, registry and source links for the chosen skills."""
    lock, registry = load(LOCK), load(REG)
    synced = {}
    for change in chosen.values():
        for path, data in change['files'].items():
            (ROOT / path).write_bytes(data)
        for path, data in change['patches'].items():
            if data:
                path.parent.mkdir(parents=True, exist_ok=True)
                path.write_bytes(data)
            elif path.exists():
                path.unlink()
        synced.update(change['sources'])
    links = {}
    moved = {split(k)[0] for k in synced}
    revisions = lock.setdefault('revisions', {})
    for key in lock['files']:
        repo, rel = split(key)
        if repo not in moved:
            continue
        old = origin(lock, key).split('/')[2]
        head = upstream.heads[repo][1]
        if key in synced:
            revisions.pop(key, None)
            lock['files'][key] = sha(synced[key])
            cached = CACHE / repo / head / rel
            cached.parent.mkdir(parents=True, exist_ok=True)
            cached.write_bytes(synced[key])
            if old != head:
                links[f'https://github.com/{repo}/blob/{old}/{rel}'] = f'https://github.com/{repo}/blob/{head}/{rel}'
            continue
        current = upstream.read(repo, rel)
        if current is None or sha(current) != lock['files'][key]:
            revisions[key] = old
        else:
            revisions.pop(key, None)
            if old != head:
                links[f'https://github.com/{repo}/blob/{old}/{rel}'] = f'https://github.com/{repo}/blob/{head}/{rel}'
    for repo in moved:
        lock['repositories'][repo]['commit'] = upstream.heads[repo][1]
    if not revisions:
        lock.pop('revisions')
    LOCK.write_text(dump(lock))
    for row in registry['skills']:
        row['source_urls'] = [links.get(u, u) for u in row['source_urls']]
        if row['skill'] in chosen:
            folder = (ROOT / row['path']).parent
            row['files'] = {p.relative_to(folder).as_posix(): sha(p.read_bytes())
                            for p in sorted(folder.rglob('*'))
                            if p.is_file() and '__pycache__' not in p.parts and p.suffix != '.pyc'}
            row['sha256'] = row['files']['SKILL.md']
    REG.write_text(dump(registry))
    for doc in [ROOT / 'SKILL-SOURCES.md', *ROOT.glob('*/THIRD-PARTY-NOTICES.md')]:
        text = original = doc.read_text()
        for old, new in links.items():
            text = re.sub(re.escape(old) + r'(?=\))', new, text)
        if text != original:
            doc.write_text(text)


def attempt(chosen, check, upstream):
    """Apply chosen on a clean tree and run the check. Return (ok, last output line)."""
    run('git', 'reset', '-q', '--hard')
    run('git', 'clean', '-fdq')
    apply(chosen, upstream)
    if not check:
        return True, ''
    proc = subprocess.run(check, shell=True, cwd=ROOT, capture_output=True)
    out = (proc.stdout + proc.stderr).decode(errors='replace').strip().splitlines()
    return proc.returncode == 0, (out[-1] if out else 'check failed')


def main():
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument('--report', required=True, type=Path)
    parser.add_argument('--check', help='shell command that must pass for a skill to be kept')
    args = parser.parse_args()
    require(not run('git', 'status', '--porcelain'), 'Run from a clean checkout')
    lock, policy = load(LOCK), load_rules()
    registry = {row['skill']: row for row in load(REG)['skills']}
    raw = sources(lock, True)
    failed = {}
    with tempfile.TemporaryDirectory() as scratch:
        upstream = Upstream(scratch)
        candidates, skipped, notes = plan(lock, raw, policy, registry, upstream)
        kept = dict(candidates)
        if kept:
            ok, _ = attempt(kept, args.check, upstream)
            if not ok:
                kept = {k: v for k, v in candidates.items() if not v['files']}
                for skill in sorted(k for k, v in candidates.items() if v['files']):
                    ok, why = attempt({**kept, skill: candidates[skill]}, args.check, upstream)
                    if ok:
                        kept[skill] = candidates[skill]
                    else:
                        failed[skill] = why
                ok, why = attempt(kept, args.check, upstream)
                require(ok, 'Accepted set failed its check: ' + why)
        heads = {repo: commit for repo, (_, commit) in upstream.heads.items()}
    updated = sorted(k for k in kept if kept[k]['files'])
    if not updated:
        run('git', 'reset', '-q', '--hard')
        run('git', 'clean', '-fdq')
    manual = sorted({k for k, v in policy.items() if v.get('mode') not in AUTO} | (set(registry) - set(policy)))
    lines = ['Monthly upstream sync. Review the diff, then mark it ready and merge. Nothing here merges by itself.', '',
             '| Upstream | Pinned | Newest |', '|---|---|---|']
    lines += [f'| {r} | {lock["repositories"][r]["commit"][:9]} | {heads[r][:9]} |' for r in sorted(heads)]
    lines += ['', f'**Updated ({len(updated)}):** ' + (', '.join(updated) or 'none')]
    if skipped:
        lines += ['', f'**Left unchanged, needs a manual merge ({len(skipped)}):**']
        lines += [f'- {k}: {v}' for k, v in sorted(skipped.items())]
    if failed:
        lines += ['', f'**Left unchanged, checks failed after the update ({len(failed)}):**']
        lines += [f'- {k}: `{v[:200]}`' for k, v in sorted(failed.items())]
    if notes:
        lines += ['', '**Notes:**'] + [f'- {k}: {v}' for k, v in sorted(notes.items())]
    lines += ['', f'**Not auto-synced ({len(manual)}):** ' + ', '.join(manual), '',
              'Checks run on the result: ' + (f'`{args.check}`' if args.check else 'none')]
    args.report.write_text('\n'.join(lines) + '\n')
    print('\n'.join(lines))
    print('changed' if run('git', 'status', '--porcelain') else 'no changes')


if __name__ == '__main__':
    main()
