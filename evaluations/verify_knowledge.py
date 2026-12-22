"""Verify the scoped edition and syntax of its examples without running examples."""
from collections import Counter
import hashlib
import os
import json
from pathlib import Path
import re
import shutil
import sqlite3
import subprocess

import yaml

root = Path(__file__).resolve().parents[1]
registry = json.loads((root / 'metadata/skill-registry.json').read_text())
market = json.loads((root / '.claude-plugin/marketplace.json').read_text())
checks = Counter()
skipped = Counter()


def require(valid, detail):
    if not valid:
        raise ValueError(str(detail))


def digest(path):
    require(path.is_file() and not path.is_symlink(), path)
    return hashlib.sha256(path.read_bytes()).hexdigest()


def tsx(snippets):
    if not shutil.which('node'):
        return False
    parser = """
const texts = JSON.parse(require('fs').readFileSync(0, 'utf8'));
let babel, bundle;
try { babel = require('@babel/parser') } catch {}
if (!babel) {
  try {
    const lib = require('path').dirname(require.resolve('playwright/package.json'));
    bundle = require(require('path').join(lib, 'lib/transform/babelBundle.js'));
  } catch { process.exit(77) }
  if (!bundle.babelParse) process.exit(77);
}
for (const [text, component, file] of texts) {
  try {
    if (babel) {
      babel.parse(text, {sourceType:'module', plugins:['typescript','jsx'],allowReturnOutsideFunction:component});
    } else {
      if (component) process.exit(77);
      bundle.babelParse(text, 'example.tsx', true);
    }
  } catch (err) { console.error(file, err.message); process.exit(1); }
}
"""
    proc = subprocess.run(['node', '-e', parser], text=True, input=json.dumps(snippets))
    if proc.returncode == 77:
        return False
    proc.check_returncode()
    return True


def check_fragment(entry, lang, code, f):
    mode = entry['parser']
    require(entry['reason'].strip() and lang == entry['language'], f)
    if mode == 'locked-fragment':
        # Upstream block mixing languages or loose snippets; no parser applies.
        # The digest still fails the check when the block changes.
        skipped[f'{lang} (locked fragment, not parsed)'] += 1
        return
    if (lang, mode) == ('tsx', 'component-return'):
        tsx_batch.append([code, True, str(f)])
        return
    if (lang, mode) == ('tsx', 'jsx-siblings'):
        start = re.search(r'^<[A-Z]', code, re.M)
        require(start, f)
        i = start.start()
        tsx_batch.append([code[:i] + '\n<>\n' + code[i:] + '\n</>', False, str(f)])
        return
    if (lang, mode) == ('bash', 'command-template'):
        filled, count = re.subn(r'<[a-z][a-z0-9.-]*>', 'example', code)
        require(count, f)
        subprocess.run(['bash','-n'], text=True, input=filled, check=True)
    elif (lang, mode) == ('json', 'pagination-template'):
        require(code.count('[...]') == 1, f)
        parsed = json.loads(code.replace('[...]', '[]'))
        require(parsed['data'] == [] and parsed['meta']['has_next'] is True, f)
    elif (lang, mode) in (('hcl', 'terraform'), ('sql', 'postgres')):
        try:
            if lang == 'hcl':
                from hcl2 import loads
                require(loads(code), f)
            else:
                from pglast import parse_sql
                require(parse_sql(code), f)
        except ImportError:
            if strict_fragments:
                raise
            skipped[mode + ' (locked block, parser missing)'] += 1
            return
    else:
        raise ValueError('Unsupported exception ' + str(f))
    checks[mode] += 1


tsx_batch = []
exceptions = json.loads((root / 'metadata/example-exceptions.json').read_text())
seen = set()
managed = {}
strict_fragments = os.environ.get('CHECK_ALL_FRAGMENT_PARSERS') == '1'


def example(lang, code, path):
    if lang == 'python':
        compile(code, str(path), 'exec')
    elif lang == 'json':
        json.loads(code)
    elif lang in ('bash', 'sh'):
        subprocess.run([lang, '-n'], input=code, text=True, check=True)
    elif lang == 'yaml':
        list(yaml.safe_load_all(code))
    elif lang == 'tsx':
        tsx_batch.append([code,False,str(path)])
        return
    elif lang == 'hcl':
        # The guide uses a single Terraform module rename. Limit the check to that grammar.
        block = re.fullmatch(r'\s*moved\s*\{\s*from\s*=\s*module\.([\w-]+)\s+to\s*=\s*module\.([\w-]+)\s*\}\s*', code)
        require(block and block[1] != block[2], (path, 'invalid moved example'))
        lang = 'hcl (moved only)'
    elif lang == 'sql' and 'database-migrations' in path.parts:
        # Local fixture, no production data or evaluation of SQL expressions.
        with sqlite3.connect(':memory:') as db:
            db.execute('CREATE TABLE customers (display_name TEXT, full_name TEXT)')
            db.execute('EXPLAIN ' + code)
        lang = 'sql (SQLite plan)'
    elif lang == 'sql':
        # Existing dialect cheat sheets mix fragments and queries. Do not execute them.
        stripped = re.sub(r"""'(?:''|[^'])*'|"(?:""|[^"])*"|`[^`]*`|--[^\n]*|/\*.*?\*/""", '', code, flags=re.S)
        level = 0
        for token in stripped:
            level += (token == '(') - (token == ')')
            require(level >= 0, path)
        require(level == 0 and stripped.strip() and not re.search(r"""['"`]""", stripped), path)
        lang = 'sql (delimiters only)'
    else:
        if lang not in ('', 'markdown', 'text'):
            skipped[lang] += 1
        return
    checks[lang] += 1


entries = {p['name']: p for p in market['plugins']}
source_lock = json.loads((root / 'metadata/upstream-lock.json').read_text())
for config in (root / 'metadata/integrations').glob('*.json'):
    for skill, policy in json.loads(config.read_text()).items():
        plugin,slug = skill.split('/')
        for rel,key in policy.get('managed',{}).items():
            require(key in source_lock['skills'][skill] and key in source_lock['files'],key)
            require('knowledge-base' not in Path(rel).parts,rel)
            managed[f'{plugin}/skills/{slug}/'+rel] = key
        for aux, key in policy.get('auxiliary', {}).items():
            path = root / aux
            require(path.resolve().is_relative_to(root / config.stem / 'docs'), aux)
            require(key in source_lock['skills'][skill] and digest(path) == source_lock['files'][key], aux)
records = {s['path']: s for s in registry['skills']}
scope = registry['scope']
require(len(entries) == len(market['plugins']), 'Duplicate plugin')
require(len(records) == len(registry['skills']) > 0, 'Empty or duplicate registry')
require(len(set(scope)) == len(scope), 'Duplicate scope')
connectors = {}
files = set()
links = 0
for name in scope:
    folder = root / name
    require(entries[name]['source'] == './' + name and entries[name]['displayName'].strip(), name)
    manifest = json.loads((folder / '.claude-plugin/plugin.json').read_text())
    require(manifest['name'] == name and re.fullmatch(r'\d+\.\d+\.\d+', manifest['version']), name)
    readme = (folder / 'README.md').read_text()
    require(f"claude plugin install {name}@{market['name']}" in readme, name)
    config = folder / '.mcp.json'
    if config.exists():
        require(json.loads(config.read_text())['mcpServers'], config)
        connectors[str(config.relative_to(root))] = digest(config)
    for path in (folder / 'skills').glob('*/SKILL.md'):
        key = path.relative_to(root).as_posix()
        files.add(key)
        record = records[key]
        doc = path.read_text()
        require(doc.startswith('---\n') and '\n---\n' in doc, key)
        header = yaml.safe_load(doc.split('---', 2)[1])
        require(header.get('disable-model-invocation', False) is record.get('manual', False), f'Invocation policy mismatch: {key}')
        require(header['name'] == path.parent.name and header['description'].strip(), key)
        require(record['skill'] == name + '/' + header['name'], key)
        require(str(path.relative_to(folder)) in readme, f'Missing guide entry: {key}')
        require(digest(path) == record['sha256'], f'Changed: {key}')
        if record['status'] in ('extended', 'adapted'):
            urls = record['source_urls']
            require(urls and all(re.search('/blob/[a-f0-9]{40}/', u) for u in urls), key)
        actual = {}
        for f in path.parent.rglob('*'):
            require(not f.is_symlink(), f)
            if not f.is_file() or '__pycache__' in f.parts or f.suffix == '.pyc':
                continue
            rel = f.relative_to(path.parent).as_posix()
            actual[rel] = digest(f)
            require(actual[rel] == record['files'].get(rel), f'Changed or extra: {f.relative_to(root)}')
            if f.suffix == '.py':
                compile(f.read_bytes(), str(f), 'exec')
            if f.suffix != '.md':
                continue
            content = f.read_text()
            for lang, code in re.findall(r'^```([^\n]*)\n(.*?)^```[ \t]*$', content, re.S | re.M):
                src = f.relative_to(root).as_posix()
                block = hashlib.sha256((lang+'\n'+code).encode()).hexdigest()
                note = exceptions.get(src,{}).get(block)
                if note is None:
                    example(lang.strip(), code, f)
                    continue
                require(src in managed and managed[src] == note['source'], src)
                require((src,block) not in seen, 'Duplicate exception '+src)
                seen.add((src,block))
                check_fragment(note, lang, code, f)
            # Upstream report templates whose only links are placeholders.
            for template in {
                'product-management/skills/wayfinder/SKILL.md':
                    ['- [<closed ticket title>](link): <one-line gist of the answer>'],
                'academic-research/skills/deep-research/SKILL.md':
                    ['- Key point ([Source Name](url))', '- Supporting data ([Source Name](url))',
                     '1. [Title](url) — [one-line summary]'],
            }.get(f.relative_to(root).as_posix(), []):
                require(content.splitlines().count(template) == 1, 'Link template changed: ' + template)
                content = content.replace(template, '', 1)
            for url in re.findall(r'\]\(([^)]+)\)', content):
                if url.startswith(('https:', 'http:', '#', 'mailto:')):
                    continue
                dest = (f.parent / url.split('#')[0]).resolve()
                require(dest.is_file() and folder in dest.parents, (f, url))
                links += 1
        require(actual == record['files'], f'Missing in {key}: {record["files"].keys() - actual.keys()}')
require(seen == {(p,h) for p,blocks in exceptions.items() for h in blocks}, 'Stale fragment exception')
for component in (False, True):
    batch = [item for item in tsx_batch if item[1] is component]
    if not batch:
        continue
    if tsx(batch):
        checks['tsx'] += len(batch)
    else:
        require(not strict_fragments, 'Install Node and @babel/parser')
        skipped['tsx (requires Node and @babel/parser)'] += len(batch)
require(files == records.keys(), files ^ records.keys())
require(connectors == registry['connectors'], 'Missing, extra or changed MCP configuration')
print(len(files), 'skills across', len(scope), 'plugins,', links, 'links,',
      sum(len(s['files']) for s in records.values()), 'skill files,', len(connectors), 'connector files')
print('Example checks:', dict(checks))
print('Unchecked languages:', dict(skipped))
print(dict(Counter(s['status'] for s in records.values())))
