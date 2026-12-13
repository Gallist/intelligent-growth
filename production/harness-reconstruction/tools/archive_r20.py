from pathlib import Path
import json,hashlib,shutil,subprocess,re
R=Path.cwd();T=R/'xiaopu-native/template';repo=Path.home()/'Desktop/智能增长';src=Path.home()/'Desktop/可视化视频'
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
for v in (19,20):
 d=T/f'out/full-review-r{v}';q=json.loads((d/'qa-summary.json').read_text());assert q['frames']==12647 and q['decode']=='pass' and q['audio_original_hash_match']
 times=re.findall(r'freeze_start: ([\d.]+)',(d/'qa.log').read_text())
 text=f'# R{v}｜全长镜头精修\n\n实际成片：12647帧，30fps，540p，完整解码、黑帧{q["black_events"]}、冻结报警{q["freeze_events"]}，原音轨哈希一致。本版重制{q["patched_frames"]}帧，冻结起点：{times}。不因分辨率扣分。\n'
 if v==19:text+='九组镜头：马具、DeepSeek、TRAE、对比数值、工具环、约束、终端、比较图、资产复用。实际27组同帧抽查；马具剪影不足，底图非目标公告；未独立听审。R19作为历史候选保留。\n'
 else:text+='五组重制：以CC0马具特写替换剪影；下载并核验2026-08-13 DeepSeek官方公告HTML、实际Chrome截图，裁取真实正文；四个模型名称据原片转绘；终端政策分阶段强调；资产迁移分阶段展示。实际15组同帧抽查。R18→R19→R20全长冻结11→4→1。仍有一处终端静止，原片马车运动未还原，真实榜单和TRAE界面尚未取得，部分原文与字幕待核验，未进行全长正常速度听审/播放测量。暂评64/100（还原16/25、美术13/20、动画14/25、语义14/20、观看7/10），仅本轮抽样诊断，不是用户验收，未达到100分。\n'
 (d/f'RESULT-R{v}.md').write_text(text)
paths=[R/'tools/render_r19_targeted.py',R/'tools/render_r20_targeted.py',R/'tools/refine_r19_local.py',R/'tools/refine_r20_local.py']+list((T/'public/key-r20').glob('*'))
for v in (19,20):
 paths.extend(p for p in (T/f'out/full-review-r{v}').rglob('*') if p.is_file() and not p.is_symlink())
mp=repo/'docs/asset-manifest.json';idx={e['path']:e for e in json.loads(mp.read_text())};new=[]
for p in paths:
 rel=p.relative_to(src).as_posix()
 ok=p.suffix in {'.py','.md','.json','.log','.txt'} or p.name=='horse-bridle.jpg'
 idx[rel]={'path':rel,'bytes':p.stat().st_size,'sha256':sha(p),'status':'git' if ok else 'local-only','reason':'source, CC0 image or QA' if ok else 'source evidence or internal video'}
 if ok:
  dst=repo/rel;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,dst);new.append(rel)
mp.write_text(json.dumps(list(idx.values()),ensure_ascii=False,indent=2))
subprocess.run(['git','-C',str(repo),'add','-f','--']+new,check=True)
subprocess.run(['git','-C',str(repo),'add','docs/asset-manifest.json'],check=True)
print('Archived files:',len(new),flush=True)

