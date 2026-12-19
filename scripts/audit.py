"""Read-only skill inventory. Only --write updates the generated audit."""
import argparse, collections, concurrent.futures, difflib, hashlib, itertools, json, os, re
from pathlib import Path
import subprocess
from urllib.request import urlopen
import yaml

ROOT = Path(__file__).resolve().parents[1]
META = ROOT/'metadata'
CACHE = Path(os.environ.get('SKILL_CACHE', Path.home()/'.cache/knowledge-work-plugins')).resolve()
TOKENIZER = 'anthropics/anthropic-tokenizer-typescript/4d75e64d32fe5cd2b5a24d954242f9fab12e8b4b/claude.json'
VOCAB = '58dad83d85e9cd57be209172449ebfbc395df2b455c11fe8b7e5b661e6f462ad'
LOCK = META/'upstream-lock.json'
REG = META/'skill-registry.json'
REPORT = META/'skill-audit.json'


def require(ok, detail):
    if not ok:
        raise ValueError(detail)


def load(path):
    return json.loads(path.read_text(encoding='utf-8'))


def dump(data):
    return json.dumps(data, indent=2, ensure_ascii=False)+'\n'


def sha(data):
    return hashlib.sha256(data).hexdigest()


def split(key):
    a,b,rel = key.split('/',2)
    require(re.fullmatch(r'[A-Za-z0-9_.\-/]+',key) and all(v not in ('','.','..') for v in key.split('/')),key)
    return a+'/'+b,rel


def origin(lock,key):
    repo,rel=split(key)
    rev=lock.get('revisions',{}).get(key,lock['repositories'][repo]['commit'])
    require(re.fullmatch('[0-9a-f]{40}',rev),rev)
    return f'{repo}/{rev}/{rel}'


def cached(rel,digest,fetch=False,remote=None):
    path=CACHE/rel
    require(path.resolve().is_relative_to(CACHE),rel)
    if fetch and not path.exists():
        with urlopen('https://raw.githubusercontent.com/'+(remote or rel),timeout=45) as response:
            data=response.read(8_000_001)
        require(len(data)<=8_000_000 and sha(data)==digest,'Unexpected source: '+rel)
        path.parent.mkdir(exist_ok=True,parents=True)
        path.write_bytes(data)
    require(path.is_file() and sha(path.read_bytes())==digest,'Missing or changed cache: '+rel)
    return path


def sources(lock,fetch):
    cached('claude.json',VOCAB,fetch,TOKENIZER)
    def read(key):
        return key,cached(origin(lock,key),lock['files'][key],fetch).read_bytes()
    with concurrent.futures.ThreadPoolExecutor(5) as pool:
        return dict(pool.map(read,lock['files']))


def tokens(strings):
    return json.loads(subprocess.check_output(['node',str(ROOT/'scripts/count.cjs'),str(CACHE/'claude.json')],
                                              input=json.dumps(strings).encode()))


def delta(a,b):
    left=a.splitlines(keepends=True)
    right=b.splitlines(keepends=True)
    edits=difflib.SequenceMatcher(None,left,right,autojunk=False).get_opcodes()
    return dict(added=sum(v-u for op,i,j,u,v in edits if op!='equal'),
                removed=sum(j-i for op,i,j,u,v in edits if op!='equal'),
                old_bytes=len(a),new_bytes=len(b))


def safe(path):
    require(path.resolve().is_relative_to(ROOT) and not path.is_symlink(),path)
    return path


def audit(fetch=False):
    reg=load(REG)
    lock=load(LOCK)
    raw=sources(lock,fetch)
    rules={k:v for f in sorted((META/'integrations').glob('*.json')) for k,v in load(f).items()}
    entries=reg['skills']
    require(len(entries)==len(lock['skills']) and {s['skill'] for s in entries}==lock['skills'].keys(),'Scope drift')
    found={str(p.relative_to(ROOT)) for plugin in reg['scope'] for p in (ROOT/plugin/'skills').glob('*/SKILL.md')}
    require(found=={e['path'] for e in entries},'Unregistered or missing skill')
    rows=[];strings=[];words={}
    for entry in entries:
        key=entry['skill']
        main=safe(ROOT/entry['path'])
        files={p.relative_to(main.parent).as_posix():safe(p).read_bytes() for p in main.parent.rglob('*')
               if p.is_file() and '__pycache__' not in p.parts and p.suffix!='.pyc'}
        require({p:sha(d) for p,d in files.items()}==entry['files'] and sha(files['SKILL.md'])==entry['sha256'],key)
        links=lock['skills'][key]
        base=links[0]; repo,source=split(base)
        local=files['SKILL.md'].decode()
        header=yaml.safe_load(local.split('---',2)[1])
        desc=header['description'].strip()
        require(header['name']==key.split('/')[1] and header.get('disable-model-invocation',False)==entry.get('manual',False),key)
        strings.extend((desc,local))
        words[key]=set(re.findall(r'[a-z0-9]{3,}',desc.lower()))-set('the and use for with that this when from'.split())
        changes={}
        for name,data in sorted(files.items()):
            match=base if name=='SKILL.md' else base.rsplit('/',1)[0]+'/'+name
            if match not in links:
                match=next((x for x in links if x.endswith('/'+name)),None)
            if not match:
                match=next((x for x in links if raw[x]==data),None)
            if match and raw[match]==data:continue
            changes[name]={'against':match,**delta(raw[match] if match else b'',data)}
        status=('custom' if repo.startswith('jonatansetiabayupermana01-eng/') else
                'composed' if entry['status']=='adapted' and len(entry['source_urls'])>1 else
                'upstream' if not changes else 'extended' if entry['status']=='extended' else 'patched')
        row=dict(skill=key,path=entry['path'],status=status,registry_status=entry['status'],
                 comparison_base=base,commit=origin(lock,base).split('/')[2],origins=links,
                 licenses=sorted({lock['repositories'][split(x)[0]]['license'] for x in links}),
                 invocation='manual' if entry.get('manual') else 'auto',description_chars=len(desc),
                 primary_diff=delta(raw[base],files['SKILL.md']),changes=changes,
                 dependencies=sorted({p for p in re.findall(r'\[(?:[^\]]+)\]\(([^)]+)\)',local) if not p.startswith(('https:', 'http:','#'))}),
                 scripts=sorted(f for f in files if f.startswith('scripts/')),
                 sync=rules.get(key,{}).get('mode','review'))
        rows.append(row)
    counts=tokens(strings)
    for i,row in enumerate(rows):
        row.update(description_tokens=counts[i*2],guide_tokens=counts[i*2+1])
    budget=load(META/'skill-baseline.json')
    require(set(budget['skills'])==set(words) and budget['snapshot']==lock['base'] and
            budget['tokenizer']==TOKENIZER,'Baseline changed')
    require(sum(counts[::2])<=budget['description_tokens'] and
            sum(row['description_tokens'] for row in rows if row['invocation']=='auto')
            <=budget['automatic_description_tokens'],'Description budget exceeded')
    pairs=[]
    for a,b in itertools.combinations(sorted(words),2):
        j=len(words[a]&words[b])/max(1,len(words[a]|words[b]))
        if j>=0.25:pairs.append([a,b,round(j,3)])
    return dict(snapshot=lock['base'],tokenizer=TOKENIZER,scope=reg['scope'],files=sum(len(x['files']) for x in entries),
                status_counts=dict(collections.Counter(row['status'] for row in rows)),
                description_tokens=sum(counts[::2]),automatic_description_tokens=sum(row['description_tokens'] for row in rows if row['invocation']=='auto'),
                guide_tokens=sum(counts[1::2]),long_descriptions=[x['skill'] for x in rows if x['description_tokens']>100],
                lexical_review=pairs,skills=rows)


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--fetch',action='store_true')
    p.add_argument('--write',action='store_true')
    args=p.parse_args()
    report=audit(args.fetch)
    if args.write:REPORT.write_text(dump(report))
    else:require(load(REPORT)==report,'Audit drift')
    print(dump({k:v for k,v in report.items() if k not in ('skills','scope','lexical_review')}))
