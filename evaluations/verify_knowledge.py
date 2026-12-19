"""Check edition metadata, example syntax, plugin names, and local skill links."""
from pathlib import Path
import json, re, hashlib, collections
import yaml

root = Path(__file__).resolve().parents[1]
registry = json.loads((root / 'metadata/skill-registry.json').read_text())
market = json.loads((root / '.claude-plugin/marketplace.json').read_text())
entries = {p['name']:p for p in market['plugins']}
assert len(entries) == len(market['plugins'])
records = {s['path']:s for s in registry['skills']}
assert len(records) == len(registry['skills'])
found = set()
links = 0
examples = 0
for name in registry['scope']:
    folder = root / name
    assert entries[name]['source'] == './'+name
    manifest = json.loads((folder/'.claude-plugin/plugin.json').read_text())
    assert manifest['name'] == name
    assert re.fullmatch(r'\d+\.\d+\.\d+', manifest['version'])
    for f in (folder/'skills').glob('*/SKILL.md'):
        key = f.relative_to(root).as_posix()
        found.add(key)
        record = records[key]
        doc = f.read_text()
        header = yaml.safe_load(doc.split('---', 2)[1])
        assert doc.startswith('---\n') and header['name'] == f.parent.name, key
        assert header['description'].strip() and record['skill'] == name+'/'+header['name'], key
        assert hashlib.sha256(f.read_bytes()).hexdigest() == record['sha256'], key
        if record['status'] in ('extended','adapted'):
            assert record['source_urls'] and all(re.search('/blob/[a-f0-9]{40}/', u) for u in record['source_urls'])
        for md in f.parent.rglob('*.md'):
            content = md.read_text()
            if record['status']=='adapted':
                for lang, code in re.findall(r'^```(python|json)\n(.*?)^```', content, re.S|re.M):
                    if lang=='python':
                        compile(code, str(md), 'exec')
                    else:
                        json.loads(code)
                    examples += 1
            for url in re.findall(r'\]\(([^)]+)\)',content):
                if url.startswith(('https:','http:','#','mailto:')):continue
                dest = (md.parent/url.split('#')[0]).resolve()
                assert dest.is_file() and folder in dest.parents, (md, url)
                links += 1
assert found == records.keys()
print(len(found), 'skills across',len(registry['scope']), 'plugins,', links,'links,',examples,'Python/JSON examples')
print(dict(collections.Counter(s['status'] for s in records.values())))
