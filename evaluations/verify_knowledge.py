"""Verify the scoped edition and syntax of its examples without running examples."""
from collections import Counter
import hashlib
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


def tsx(code):
    if not shutil.which('node'):
        return False
    parser = """
const text = require('fs').readFileSync(0, 'utf8');
let babel;
try { babel = require('@babel/parser') } catch {}
if (babel) {
  babel.parse(text, {sourceType:'module',plugins:['typescript','jsx']});
} else {
  let bundle;
  try {
    const lib = require('path').dirname(require.resolve('playwright/package.json'));
    bundle = require(require('path').join(lib, 'lib/transform/babelBundle.js'));
  } catch { process.exit(77) }
  if (!bundle.babelParse) process.exit(77);
  bundle.babelParse(text, 'example.tsx', true);
}
"""
    proc = subprocess.run(['node', '-e', parser], text=True, input=code)
    if proc.returncode == 77:
        return False
    proc.check_returncode()
    return True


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
        if not tsx(code):
            skipped['tsx (requires Node and @babel/parser)'] += 1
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
                example(lang.strip(), code, f)
            for url in re.findall(r'\]\(([^)]+)\)', content):
                if url.startswith(('https:', 'http:', '#', 'mailto:')):
                    continue
                dest = (f.parent / url.split('#')[0]).resolve()
                require(dest.is_file() and folder in dest.parents, (f, url))
                links += 1
        require(actual == record['files'], f'Missing in {key}: {record["files"].keys() - actual.keys()}')
require(files == records.keys(), files ^ records.keys())
require(connectors == registry['connectors'], 'Missing, extra or changed MCP configuration')
print(len(files), 'skills across', len(scope), 'plugins,', links, 'links,',
      sum(len(s['files']) for s in records.values()), 'skill files,', len(connectors), 'connector files')
print('Example checks:', dict(checks))
print('Unchecked languages:', dict(skipped))
print(dict(Counter(s['status'] for s in records.values())))
