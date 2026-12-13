import json, math
from pathlib import Path
r=Path.cwd()
data=json.loads((r/'workflow/05-storyboard/shot-seeds.json').read_text())
trans=json.loads((r/'source/transcript-reference.json').read_text())['segments']
# The source has phrase-level ASR; do not invent precise word times.
fix={'OpenN':'OpenAI','Clown':'Claude','Deepseak':'DeepSeek','Harnace':'Harness','Harnace':'Harness','Harnace':'Harness','Harnace':'Harness','Harnace':'Harness','Harnace':'Harness','Harnace':'Harness','DeepSync':'DeepSeek','Lanchin':'LangChain','lancheen':'LangChain','Cloud Code':'Claude Code','Cloud那家公司':'Claude 那家公司','Clowd':'Claude','agents.md':'AGENTS.md','杀箱':'沙箱','紫agents':'子 Agent','紫agent':'子 Agent','Scale':'Skill','scale':'Skill','全线':'权限','小谱':'小普','AIS扫忙':'AI 扫盲','提日词':'提示词','联系了好几篇':'连写了好几篇','拿它当标题':'拿它当标题','一个词被反复提起':'一个词被反复提起','马距':'马具','江城和玩具':'缰绳和挽具','会地材料':'会递材料','200多度好':'200多行','270度好':'270多行','新评装就久':'新瓶装旧酒'}
cues=[]
for i,s in enumerate(trans):
 t=s['text']
 for a,b in fix.items():t=t.replace(a,b)
 cues.append({'id':f's{i+1:03d}','start':s['start'],'end':s['end'],'start_frame':round(s['start']*30),'end_frame':round(s['end']*30),'text':t,'confidence':'ASR draft; phrase time, not word time'})
(r/'workflow/03-voice/cues.json').write_text(json.dumps(cues,ensure_ascii=False,indent=2))
shots=[]
for i,(start,kind,title,detail,asset,tone) in enumerate(data):
 end=data[i+1][0] if i+1<len(data) else 421.628005
 src=[c['id'] for c in cues if c['start']<end and c['end']>start]
 motion={'source':'Continuity transition / Reveal','live':'Original footage; boundaries provisional','keyword':'Scale in + Reveal','cloud':'Stagger / Scale in','car':'Layout animation / separation','loop':'Stagger / path reveal','loop-remove':'Shared element / remove model','outer':'Nested ring / sequential sectors','prop':'Origin-aware Scale in','terminal':'Mask / stepped text reveal','compare':'Comparative layout animation','progress':'Number ticker / fill','flow':'Stagger / Translate','chapter':'Scale in / chapter card','timeline':'Stagger / path reveal','stairs':'Layout animation','nested':'Ring expansion','shrink':'State morph / ring contraction','dual':'Shared element transition','question':'Slide in + Reveal','headline':'Scale in + Reveal'}[kind]
 shots.append({'id':f'S{i+1:03d}','start':start,'end':end,'from':round(start*30),'to':round(end*30),'kind':kind,'title':title,'detail':detail,'asset':asset,'tone':tone,'motion':motion,'cues':src,'source_status':'original-video exception; pending frame boundary' if kind=='live' else ('actual public page screenshot; exact original excerpt not confirmed' if kind=='source' else ('upstream prop; source register retained' if asset and asset!='steering' else 'new authored graphic; exact source absent or not required')),'status':'ready for rough render'})
(r/'workflow/05-storyboard/shots.json').write_text(json.dumps(shots,ensure_ascii=False,indent=2))
md=['# STORYBOARD · 全片可执行分镜 V1','原音轨固定；ASR 句级时码；画面为内部临摹粗剪，不假装为逐字校对或原片逐镜精确复刻。','|镜头|原片时间|主体|表现|资产|对应口播|','|---|---|---|---|---|---|']
for s in shots:md.append(f"|{s['id']}|{s['start']:.3f}–{s['end']:.3f}|{s['title'].replace('|','/')}|{s['motion']}|{s['asset'] or '原创图形 / 原片人物例外'}|{','.join(s['cues'])}|")
(r/'workflow/05-storyboard/STORYBOARD.md').write_text('\n'.join(md))
print('shots',len(shots),'cues',len(cues),'full timeline',shots[-1]['end'])

