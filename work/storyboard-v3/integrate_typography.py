# coding: utf-8
from pathlib import Path
import json,urllib.request,ast,hashlib,time
r=Path('$HOME/Downloads/ai视频/production/local-reproduction/model-code-r3');h=r/'typography-integration';snippets={}
for name in ['core.py','graphics.py','coda.py']:
 s=(r/name).read_text();terms=['    d.text((cx - tw / 2 - bbox[0]'] if name=='core.py' else []
 if name=='graphics.py':snippets[name]=ast.get_source_segment(s,next(n for n in ast.parse(s).body if isinstance(n,ast.FunctionDef) and n.name=='_text'))
 elif name=='coda.py':snippets[name]='\n'.join(x for x in s.splitlines() if 'd.text(' in x)
 else:snippets[name]='\n'.join(x for x in s.splitlines() if any(t in x for t in terms))
prompt='''只返回JSON {"files":{"core.py":[{"old":"唯一精确片段","new":"替换代码"}],"graphics.py":[...],"coda.py":[...]}}。只做已有本地模块的字体API接线，不写新布局/动画。
同目录新typography模块公共接口已固定：from typography import draw_text；draw_text(draw,xy,text,size,fill,anchor=None,serif=True)->None，原位绘制，保留alpha，支持逐字缺字回退。
core.py：替换原字幕d.text一行，先函数内导入draw_text，再draw_text(d,(640,676),text,27,CREAM,anchor='mm',serif=False)。其他原测量变量可保留，不能创建底板。
graphics.py：替换整个_text函数，保持签名_text(draw,xy,s,f,fill,anchor=None)，函数内导入draw_text，直接调用draw_text(draw,xy,s,f.size,fill,anchor=anchor,serif=(f.size>=25))。不要保留原if/else重复绘制。Font参数f只取size，不把PILFont传作size。
coda.py：title中d.text那一行改导入和draw_text(d,pos,text,size,color+(a255,),anchor=anchor,serif=(size>=25))；draw_label中每项d.text那一行改导入和draw_text(d,(c[i][0],c[i][1]+yoff),LABELS[i],21,INK,anchor='mt',serif=False)。保留原RGBA层/透明度/粘贴操作，不新增第二次title。缩进严格保持。
精确原代码片段：\n'''+json.dumps(snippets,ensure_ascii=False)
b={'model':'SenseNova-6.8-Code2Video','messages':[{'role':'user','content':prompt}],'max_tokens':1100,'temperature':0,'chat_template_kwargs':{'enable_thinking':False},'response_format':{'type':'json_object'}};h.with_suffix('.request.json').write_text(json.dumps(b,ensure_ascii=False,indent=2));t=time.monotonic()
with urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:18080/v1/chat/completions',data=json.dumps(b,ensure_ascii=False).encode(),headers={'Content-Type':'application/json'}),timeout=900) as f:d=json.load(f)
h.with_suffix('.response.json').write_text(json.dumps(d,ensure_ascii=False,indent=2));c=d['choices'][0]
if c.get('finish_reason')=='length':raise RuntimeError('truncated')
a=json.loads(c['message']['content']);updates={}
for name,patches in a['files'].items():
 assert name in snippets;s=(r/name).read_text();new=s
 for v in patches:
  assert new.count(v['old'])==1;new=new.replace(v['old'],v['new'],1)
 ast.parse(new);updates[name]=(s,new)
for name,(s,new) in updates.items():
 (r/(name+'.before-typography.txt')).write_text(s);(r/name).write_text(new)
h.with_suffix('.receipt.json').write_text(json.dumps({'elapsed':time.monotonic()-t,'authorship':'Local-model typography API integration patches, mechanical application','sha256':{n:hashlib.sha256(x[1].encode()).hexdigest() for n,x in updates.items()}},indent=2));print('Applied local-model V3 typography integration',flush=True)
