# coding: utf-8
from pathlib import Path
import json,urllib.request,ast,hashlib,time
r=Path('$HOME/Downloads/ai视频/production/local-reproduction/model-code-r1');p=r/'coda.py';s=p.read_text();prompt='''你生成的coda.py实际运行在draw_label处报ValueError: too many values to unpack(expected2)，因为Pillow.textbbox返回(left,top,right,bottom)四项。只返回JSON {"functions":{"draw_label":"完整函数Python源码","title":"完整函数Python源码"}}，仅修这两个函数。不要textbbox，直接用Pillow anchor定位避免尺寸猜测。
已有from PIL import Image,ImageDraw；font(size)返回字体；INK是3通道RGB tuple；LABELS六中文标签。
接口draw_label(im,c,yoff=25): c是六个(x,y)坐标；对每i，d.text((c[i][0],c[i][1]+yoff),LABELS[i],font=font(21),fill=INK,anchor='mt')，水平居中，文字在点下方。
接口title(im,text,pos,size,alpha,color=INK): alpha<=0返回；创建透明RGBA层；alpha钳制0..1并转整型0..255。pos如果x==640表示居中，anchor='mm'；否则pos就是左上角，anchor='lt'。在RGBA层用font(size)、color+(alpha255,)画一次文字，最后把层用自身alpha mask贴回RGB im。不要返回Image，原位修改im。不要拆bbox、不要引用未定义w、不要重定义font/INK。'''
b={'model':'SenseNova-6.8-Code2Video','messages':[{'role':'user','content':prompt}],'temperature':0,'max_tokens':800,'chat_template_kwargs':{'enable_thinking':False},'response_format':{'type':'json_object'}};h=r/'repairs/coda-text';h.with_suffix('.request.json').write_text(json.dumps(b,ensure_ascii=False,indent=2));t=time.monotonic()
with urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:18080/v1/chat/completions',data=json.dumps(b,ensure_ascii=False).encode(),headers={'Content-Type':'application/json'}),timeout=600) as f:d=json.load(f)
h.with_suffix('.response.json').write_text(json.dumps(d,ensure_ascii=False,indent=2));c=d['choices'][0]
if c.get('finish_reason')=='length':raise RuntimeError('truncated')
a=json.loads(c['message']['content']);new=p.read_text()
for name,code in a['functions'].items():
 assert name in ['draw_label','title'];ft=ast.parse(code);assert len(ft.body)==1 and isinstance(ft.body[0],ast.FunctionDef) and ft.body[0].name==name;old=ast.get_source_segment(new,next(n for n in ast.parse(new).body if isinstance(n,ast.FunctionDef) and n.name==name));new=new.replace(old,code,1)
ast.parse(new);h.with_suffix('.original.py').write_text(s);p.write_text(new);h.with_suffix('.receipt.json').write_text(json.dumps({'elapsed':time.monotonic()-t,'sha256':hashlib.sha256(new.encode()).hexdigest(),'authorship':'Local-model helper functions mechanically replaced; runtime pending'},indent=2));print('Applied local-model coda text helper repairs',flush=True)
