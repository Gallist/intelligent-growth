# coding: utf-8
from pathlib import Path
import json,ast,re,urllib.request,hashlib,time
r=Path('$HOME/Downloads/ai视频/production/local-reproduction/model-code-r1');p=r/'sequence.py';s=p.read_text();old=ast.get_source_segment(s,next(n for n in ast.parse(s).body if isinstance(n,ast.FunctionDef) and n.name=='render_frame'))
prompt='''只返回修订后的完整Python函数render_frame(t)，不要其他函数或说明。下方是你自己已可执行的函数，所有现有API必须保留。仅按原片观测修这些时序/状态，不换布局：
1) t>=42.14时从同目录coda import render_coda并return render_coda(t)，该模块由你另次生成，负责完整经历点→作品纸卡→珍珠→项链，不再旧的直接珍珠逻辑。
2) 找到scene后必须copy.deepcopy(scene)，不修改全局SHOTS！可在函数内import copy。
3) scene.start=0时sub1节点appear=1.0，不能2.0；scene.start=12.05时q2 appear=12.2，不能13。
4) 保留原积累不在新镜头重新消失淡入：当scene.start>=29.4时，六ID的appear沿用首次全球时间：math17.95,engineering20.59,platform22.77,product26.27,user31.09,opportunity34.83。只改这些node，其他node不变。因此旧四项不会在29.4重入场；未来用户/机会仍按原时钟出现。
5) scene.start=29.4时产品product strike仅t>=30.33才true；标题t<34.83为用户聚焦（保持已有），t>=34.83改新的蓝海。
6) 原位speaker返回None，不能赋给im。caption最后仍传t。
原函数：\n'''+old
b={'model':'SenseNova-6.8-Code2Video','messages':[{'role':'user','content':prompt}],'temperature':.05,'max_tokens':1300,'chat_template_kwargs':{'enable_thinking':False}};h=r/'repairs/sequence-phases';h.with_suffix('.request.json').write_text(json.dumps(b,ensure_ascii=False,indent=2));t=time.monotonic()
with urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:18080/v1/chat/completions',data=json.dumps(b,ensure_ascii=False).encode(),headers={'Content-Type':'application/json'}),timeout=900) as f:d=json.load(f)
h.with_suffix('.response.json').write_text(json.dumps(d,ensure_ascii=False,indent=2));c=d['choices'][0]
if c.get('finish_reason')=='length':raise RuntimeError('truncated')
content=c['message']['content'].strip();m=re.search(r'```(?:python)?\s*\n(.*?)```',content,re.S);code=(m.group(1) if m else content).strip();ft=ast.parse(code)
assert len(ft.body)==1 and isinstance(ft.body[0],ast.FunctionDef) and ft.body[0].name=='render_frame'
new=s.replace(old,code,1);ast.parse(new);h.with_suffix('.original.py').write_text(s);p.write_text(new);h.with_suffix('.receipt.json').write_text(json.dumps({'elapsed':time.monotonic()-t,'usage':d.get('usage'),'sha256':hashlib.sha256(new.encode()).hexdigest(),'authorship':'Local-model exact-phase integration; mechanical function replacement; runtime still pending'},indent=2));print('Applied local-model phase-aware sequence integration',flush=True)
