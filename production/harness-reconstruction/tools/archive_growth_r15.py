from pathlib import Path
import json,hashlib,shutil,subprocess,re
src=Path.home()/'Desktop/可视化视频';repo=Path.home()/'Desktop/智能增长'
prefix=Path('production/harness-reconstruction');h=src/prefix;t=h/'xiaopu-native/template'
mfile=repo/'docs/asset-manifest.json';index={e['path']:e for e in json.loads(mfile.read_text())}
paths=[]
for p in (h/'tools').glob('*'):
 if p.is_file() and (re.search(r'r(?:09|10|11|12|13|14|15)',p.name) or p.name=='key_word_alignment.py'):paths.append(p)
for p in (t/'src').glob('*'):
 if p.is_file() and (re.search(r'[rR](?:09|10|11|12|13|14|15)',p.name) or p.name in {'CarStageHD.tsx','KeyReelHD.tsx','key-hd-entry.tsx'}):paths.append(p)
paths+=list((t/'public/key-r09').glob('*'))
for d in ['key-reel-r09','key-reel-r10','key-reel-r11','key-reel-r13','key-reel-r14','key-reel-r15','hd-check-r12','full-review-r10','full-review-r11','full-review-r13','full-review-r14','full-review-r15']:
 p=t/'out'/d
 if p.is_dir():paths.extend(f for f in p.rglob('*') if f.is_file() and not f.is_symlink())
new=[]
for f in sorted(set(paths)):
 if f.name in {'qa-port.txt','qa-server.log'} or f.name.startswith('.'):continue
 rel=f.relative_to(src).as_posix();ext=f.suffix.lower()
 approved=ext in {'.tsx','.ts','.py','.md','.json','.log','.html','.txt','.sh','.glb'} and 'word-alignment' not in f.name
 # Do not archive long transcripts or copied source media. Asset filenames explicitly licensed.
 if ext=='.glb' and '/public/key-r09/' not in rel:approved=False
 if approved and ext!='.glb':
  st=f.read_text(errors='replace')
  if any(re.search(p,st) for p in [r'ghp_[A-Za-z0-9]{30,}',r'github_pat_[A-Za-z0-9_]{40,}',r'sk-(?:proj-)?[A-Za-z0-9_-]{30,}',r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----']):raise SystemExit('Potential credential in '+rel)
 hsh=hashlib.sha256()
 with f.open('rb') as stream:
  for chunk in iter(lambda:stream.read(1024*1024),b''):hsh.update(chunk)
 index[rel]={'path':rel,'bytes':f.stat().st_size,'sha256':hsh.hexdigest(),'status':'git' if approved else 'local-only','reason':'licensed model or project source/QA' if approved else 'internal reference media / transcript'}
 if approved:
  dst=repo/rel;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(f,dst);new.append(rel)
mfile.write_text(json.dumps(list(index.values()),ensure_ascii=False,indent=2))
subprocess.run(['git','-C',str(repo),'add','-f','--']+new,check=True)
subprocess.run(['git','-C',str(repo),'add','docs/asset-manifest.json'],check=True)
print('Archived',len(new),'files. Manifest total',len(index))

