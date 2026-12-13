# coding: utf-8
from pathlib import Path
import json,ast,urllib.request,hashlib
r=Path('$HOME/Downloads/ai视频/production/local-reproduction/model-code-r3');p=r/'typography.py';s=p.read_text();old=s[s.index('    sub = None'):];h=r/'type-baseline';prompt='''只返回JSON old/new一个补丁，old逐字为下方尾部代码。实际SourceHan中文与Heiti标点混排时逗号/句号飘到顶上，原因是每字用自己的ascender或垂直中心锚。改为所有字符共享同一baseline，用Pillow anchor='ls'绘制。前面水平锚和总宽计算已做好，不改x和widths/fonts列表。
对于anchor=None或垂直'a'：baseline=y+_font(size,serif).getmetrics()[0]，主字体ascender统一。
对t/m/b锚：先对(ch,f)使用f.getbbox(ch,anchor='ls')获取4项bbox，汇总top=min(bb[1]),bottom=max(bb[3])。t:baseline=y-top；m:baseline=y-(top+bottom)/2；b:baseline=y-bottom；s:baseline=y。其他情况同a即可。
最后cx=x；循环zip(text,fonts,widths)，draw.text((cx,baseline),ch,font=f,fill=fill,anchor='ls')，cx+=w。不要按glyph各自baseline，不创建Image，不改变fill/alpha，不textbbox解构错误。只替换下面已有尾部：\n'''+old
b={'model':'SenseNova-6.8-Code2Video','messages':[{'role':'user','content':prompt}],'temperature':0,'max_tokens':800,'chat_template_kwargs':{'enable_thinking':False},'response_format':{'type':'json_object'}};h.with_suffix('.request.json').write_text(json.dumps(b,ensure_ascii=False,indent=2))
with urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:18080/v1/chat/completions',data=json.dumps(b,ensure_ascii=False).encode(),headers={'Content-Type':'application/json'}),timeout=600) as f:d=json.load(f)
h.with_suffix('.response.json').write_text(json.dumps(d,ensure_ascii=False,indent=2));c=d['choices'][0]
if c.get('finish_reason')=='length':raise ValueError('truncated')
a=json.loads(c['message']['content']);assert a['old']==old and s.count(old)==1;new=s.replace(old,a['new'],1);ast.parse(new);h.with_suffix('.original.py').write_text(s);p.write_text(new);h.with_suffix('.receipt.json').write_text(json.dumps({'authorship':'Local-model common-baseline repair mechanically applied','sha256':hashlib.sha256(new.encode()).hexdigest()},indent=2));print('Applied local-model shared font baseline correction')
