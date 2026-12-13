# coding: utf-8
from pathlib import Path
import json,urllib.request,ast,hashlib,time
r=Path('$HOME/Downloads/ai视频/production/local-reproduction/model-code-r1');p=r/'coda.py';s=p.read_text();a=s.index('            for i in range(N - 1):');z=s.index('            pr = pearl()',a);curve=s[a:z];palette=next(x for x in s.splitlines() if x.startswith('CREAM ='))
parts=[palette,"        im = background(fi, 'studio')",s[s.index('            draw_label(im, c)\n            title(im, \'把经历，变成作品'):s.index('        elif t < T_E:')],s[s.index('            draw_label(im, c)\n            title(im, \'每个经历，一颗珍珠'):s.index('        else:\n            prog')],curve,'            prog = ease((t - T_E) / 1.1)']
prompt='''只返回JSON patches数组old/new。修原coda中下列6个唯一片段，不重写其他代码。
1 调色：纸张CREAM=(221,220,192)，GOLD=(238,230,140)，INK=(242,241,217)，原行：\n'''+parts[0]+'''
2 core背景合法kind只有solid/blurred_speaker，studio换solid：\n'''+parts[1]+'''
3/4 作品卡/珍珠阶段标签当前yoff默认25，会盖住114x96纸卡。只把两个下方给定片段的draw_label(im,c)改为draw_label(im,c,61)，其余title保持：\n'''+parts[2]+'\n'+parts[3]+'''
5 原五段折线改连续U曲线：当前prog是0..1，由左至右揭示。采样j=0..150，u=j/150，x=140+990*u；初始y=320+24*sin(5*u*1.6)，最终y=300+170*sin(pi*u)，按prog插值；只保留u<=prog点，至少2点才draw.line一次，GOLD宽2。替换旧整块：\n'''+parts[4]+'''
6 E阶段漏画主标题，只剩结论。以下prog行前增加title(im,'每个经历，一颗珍珠',(92,68),48,1)，再原prog行：\n'''+parts[5]+'''\n每个old必须逐字匹配上述一个片段，不添加解释。'''
b={'model':'SenseNova-6.8-Code2Video','messages':[{'role':'user','content':prompt}],'max_tokens':1400,'temperature':.05,'chat_template_kwargs':{'enable_thinking':False},'response_format':{'type':'json_object'}};h=r/'repairs/coda-layout';h.with_suffix('.request.json').write_text(json.dumps(b,ensure_ascii=False,indent=2));t=time.monotonic()
with urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:18080/v1/chat/completions',data=json.dumps(b,ensure_ascii=False).encode(),headers={'Content-Type':'application/json'}),timeout=900) as f:d=json.load(f)
h.with_suffix('.response.json').write_text(json.dumps(d,ensure_ascii=False,indent=2));c=d['choices'][0]
if c.get('finish_reason')=='length':raise RuntimeError('truncated')
a=json.loads(c['message']['content']);new=p.read_text()
for v in a['patches']:
 if new.count(v['old'])!=1:raise ValueError('source mismatch')
 new=new.replace(v['old'],v['new'],1)
ast.parse(new);h.with_suffix('.original.py').write_text(p.read_text());p.write_text(new);h.with_suffix('.receipt.json').write_text(json.dumps({'elapsed':time.monotonic()-t,'sha256':hashlib.sha256(new.encode()).hexdigest(),'authorship':'Local-model six targeted coda patches; mechanical application; runtime pending'},indent=2));print('Applied local-model coda layout repairs',flush=True)
