from pathlib import Path
import json,hashlib,shutil,subprocess,re
R=Path.cwd();T=R/'xiaopu-native/template';O=T/'out/modules/batch-r18';F=T/'out/full-review-r18';repo=Path.home()/'Desktop/智能增长';src=Path.home()/'Desktop/可视化视频'
def sha(p):
 h=hashlib.sha256()
 with p.open('rb') as f:
  for b in iter(lambda:f.read(1048576),b''):h.update(b)
 return h.hexdigest()
scores=[(65,'终端画面为示意，默认限制还有停留'),(67,'锁与温度语义清晰，终端与源素材不同'),(65,'文章整体放大，尚缺精确原文定位'),(68,'实物素材复用，进度条为示意'),(62,'验证文档为重新排版，缺原始记录'),(64,'试卷和扫码机制可理解，非真实扫描录像'),(62,'原始文章未精准定位正文句'),(63,'规则文件为示意，真实变更记录待找'),(66,'章节连续，环图精细度不足'),(63,'文章来源真实，原文版式和引用位置有差距'),(65,'操作链清楚，部分实际画面改为抽象示意'),(64,'时间轴结构清楚，版式偏简洁'),(64,'阶梯和多层环实现，空间质感仍不足'),(64,'环厚度实际变化，原文定位待精标'),(None,'按要求保留访谈原片；不计原创动画分'),(63,'Pi 原文与四工具，仍为简化重排'),(61,'比较图转绘，具体评测出处未独立核验'),(61,'资产跨工具递送存在静止报警'),(63,'问答结构完整，原片问答证据页未取得'),(66,'真实三维回装及同车型连贯，仍为教学资产'),(62,'安全权限检查分开入场，有一处静止报警'),(None,'按要求保留作者总结原片；不计原创动画分')]
mfile=R/'docs/modules/manifest.json';m=json.loads(mfile.read_text());checks=json.loads((O/'batch-checkpoint.json').read_text())
assert len(checks)==22 and all(x.get('decode')=='pass' for x in checks)
m['baseline']='full-review-r18';m['rough_frames']=0;m['review_status']='full-length candidate, not 100-point acceptance';m['prior_baseline']='full-review-r15';m['freeze_events']=11
for j,c,(score,issue) in zip(m['modules'],checks,scores):
 assert j['id']==c['id']
 j.update(status='retained-host-checked' if c['mode']=='retained-host' else 'rendered-needs-polish',score=score,score_type='sampled visual diagnostic; no independent listening or 1x playback' if score is not None else 'retained original, excluded from authored visual score',issue=issue,black_events=c['black_events'],freeze_events=c['freeze_events'],checkpoint=str((O/j['id']/'checkpoint.json').relative_to(R)),candidate=str((O/j['id']/'visual.mp4').relative_to(R)))
mfile.write_text(json.dumps(m,ensure_ascii=False,indent=2))
report=['# R18｜22模块独立制作与全长总装','用户要求同一次会话完成所有22模块，不需要逐段确认。R16/R17/R18三轮均实际生成22段；保留原作者访谈与总结，其他20模块重制，沿用前期R15及原生动画。采用Python/Pillow逐帧合成、开源小普字体/props、Remotion/Three.js实车回装144帧；单进程串行，独立帧数、解码、SHA256检查点。R16、R17、R18 全长冻结报警29、19、11，R15为42。全片12647帧、540p、30fps、完整解码、零黑帧、原声hash相同；粗剪8237帧已全部替换，非最终审美通过。','每轮实际看过22段各三个状态，共66状态。R18仅剩M01/M18/M21独立模块各1次冻结，旧早期原生段8处。静止报警不是掉帧。未独立听审或全长正常速度人工观看，不把技术通过当100分。部分ASR字幕存在错字，部分文章截图仍未定位准确引用；终端、文件、二维码均明确为机制示意而非真实证据。M15/M22按原片三状态确认均为真人，区间切点未逐帧人工复核。','## 模块诊断','|模块|时长|静止报警|分数|具体差距|','|---|---:|---:|---:|---|']
for j in m['modules']:report.append(f"|{j['id']} {j['title']}|{j['seconds']:.2f}s|{j['freeze_events']}|{j['score'] if j['score'] is not None else '保留原片'}|{j['issue']}|")
report+=['','全片诊断暂评 60/100（还原15/25，视觉12/20，动画13/25，语义13/20，观看7/10）。非用户验收；按用户要求暂不因540p扣分。前期早期原生84.63秒及R15关键44.77秒仍需统一精修。正式终片未达100分。','本机全长：'+str(F/'harness-full-review-r18.mp4'),'恢复入口：.workflow-venv/bin/python tools/render_all_modules_r18.py；会校验脚本哈希、模块帧数与文件哈希。未验证断电、素材变更或换机恢复；本地媒体及源证据需按asset-manifest恢复。R18三维回装依赖R17 car-frames，生成入口 src/module-M20-car-r17.tsx。']
(F/'RESULT-R18.md').write_text('\n'.join(report)+'\n')
(R/'docs/modules/README.md').write_text((R/'docs/modules/README.md').read_text()+'\n## R18全量完成\n22段候选均渲染/保留原片并通过解码，粗剪0；R18全长仍有11次冻结，待人工验收。见 out/full-review-r18/RESULT-R18.md。完整批执行脚本为 tools/render_all_modules_r18.py，前置依赖 R17 三维回装素材。已验证实际整片，不是后台任务。\n')
paths=[mfile,R/'docs/modules/README.md',T/'src/module-M20-car-r17.tsx']+list((R/'tools').glob('render_all_modules_r1[678].py'))+list((R/'tools').glob('refine* r*.py'))+[R/'tools/refine_modules_r17.py',R/'tools/refine_M01_r17.py',R/'tools/refine_modules_r18.py']
for v in (16,17,18):
 for d in (T/f'out/modules/batch-r{v}',T/f'out/full-review-r{v}'):
  paths += [p for p in d.rglob('*') if p.is_file() and not p.is_symlink()]
mp=repo/'docs/asset-manifest.json';idx={e['path']:e for e in json.loads(mp.read_text())};new=[]
for p in sorted(set(paths)):
 if not p.is_file():continue
 rel=p.relative_to(src).as_posix();ok=p.suffix in {'.tsx','.py','.md','.json','.log','.txt'}
 if ok:
  st=p.read_text(errors='replace')
  if any(re.search(pat,st) for pat in [r'ghp_[A-Za-z0-9]{30,}',r'github_pat_[A-Za-z0-9_]{40,}',r'sk-(?:proj-)?[A-Za-z0-9_-]{30,}',r'-----BEGIN (?:RSA |EC |OPENSSH )?PRIVATE KEY-----']):raise SystemExit('Potential credential in '+rel)
 idx[rel]={'path':rel,'bytes':p.stat().st_size,'sha256':sha(p),'status':'git' if ok else 'local-only','reason':'module source/QA' if ok else 'internal study media and reference images'}
 if ok:
  dst=repo/rel;dst.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(p,dst);new.append(rel)
mp.write_text(json.dumps(list(idx.values()),ensure_ascii=False,indent=2))
subprocess.run(['git','-C',str(repo),'add','-f','--']+new,check=True)
subprocess.run(['git','-C',str(repo),'add','docs/asset-manifest.json'],check=True)
print('Archived',len(new),'files; indexed',len(idx))

