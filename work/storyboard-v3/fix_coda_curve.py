# coding: utf-8
from pathlib import Path
import json,urllib.request,ast,hashlib
r=Path('$HOME/Downloads/ai视频/production/local-reproduction/model-code-r1');p=r/'coda.py';h=r/'repairs/coda-curve';b={'model':'SenseNova-6.8-Code2Video','messages':[{'role':'user','content':'只返回JSON patches数组old/new，各一行替换，不重写其他代码。实际NameError sin未定义：此模块是import math，不是from math import；请给以下sin/pi加math命名空间。第三行lerp只支持二维tuple，y0/y1是标量，必须直接标量插值。三原行（保留16空格缩进）：\n                y0 = 320 + 24 * sin(5 * u * 1.6)\n                y1 = 300 + 170 * sin(pi * u)\n                y = lerp(y0, y1, prog)'}],'max_tokens':300,'temperature':0,'chat_template_kwargs':{'enable_thinking':False},'response_format':{'type':'json_object'}};h.with_suffix('.request.json').write_text(json.dumps(b,ensure_ascii=False,indent=2))
with urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:18080/v1/chat/completions',data=json.dumps(b,ensure_ascii=False).encode(),headers={'Content-Type':'application/json'}),timeout=300) as f:d=json.load(f)
h.with_suffix('.response.json').write_text(json.dumps(d,ensure_ascii=False,indent=2));a=json.loads(d['choices'][0]['message']['content']);s=p.read_text();new=s
for x in a['patches']:
 assert new.count(x['old'])==1;new=new.replace(x['old'],x['new'],1)
ast.parse(new);h.with_suffix('.original.py').write_text(s);p.write_text(new);h.with_suffix('.receipt.json').write_text(json.dumps({'authorship':'Local-model narrow curve type/namespace repair, mechanical application','sha256':hashlib.sha256(new.encode()).hexdigest()},indent=2));print('Applied local-model curve namespace/type repair')
