# coding: utf-8
from pathlib import Path
import ast,json,urllib.request,hashlib,time
r=Path('$HOME/Downloads/ai视频/production/local-reproduction/model-code-r1');p=r/'graphics.py';s=p.read_text();tree=ast.parse(s);strike=ast.get_source_segment(s,next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=='_strike'));nodes=s[s.index('    # nodes'):s.index('    # title once')];endpoints='\n'.join(x for x in s.splitlines() if x.lstrip().startswith(('fxy =','txy =')))
prompt='''只返回JSON patches数组，每项old/new，old是下方三个唯一源片段。修绘图实现，不换任何布局设计。
A 所有text/card/dot的入场alpha a当前没真正应用，只是a>0便全亮。将下面#nodes块改成每个可见节点先独立透明RGBA层（Image.new/Draw），_draw_node在该层画、最后对完整层调用已有_alpha(layer,a)，再以该层alpha粘贴回原im。调用_draw_node时a=1以免图片重复淡入。其他函数已有Image,ImageDraw,_alpha。不要重用主draw画节点，否则无法统一透明度。
'''+nodes+'''
B _strike按左上锚算bbox，但产品文字按lm绘制，导致下划线。此模块唯一strike节点是产品，其anchor为lm。给bbox显式anchor='lm'，画真正中线，其余保持。
'''+strike+'''
C 下面端点若含from_xy/to_xy就不跟positions，导致移动节点和连线脱节。保留明确端点相对node原坐标的偏移，若positions有ID，则用当前中心加这个偏移；无positions时用原明确端点或node中心。可以多行实现，变量fn/tn/lk/positions已给定。不要给整片线统一推迟，其他逻辑不改。
'''+endpoints
b={'model':'SenseNova-6.8-Code2Video','messages':[{'role':'user','content':prompt}],'temperature':.05,'max_tokens':1300,'chat_template_kwargs':{'enable_thinking':False},'response_format':{'type':'json_object'}};h=r/'repairs/transitions';h.with_suffix('.request.json').write_text(json.dumps(b,ensure_ascii=False,indent=2));t=time.monotonic()
with urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:18080/v1/chat/completions',data=json.dumps(b,ensure_ascii=False).encode(),headers={'Content-Type':'application/json'}),timeout=600) as f:d=json.load(f)
h.with_suffix('.response.json').write_text(json.dumps(d,ensure_ascii=False,indent=2));c=d['choices'][0]
if c.get('finish_reason')=='length':raise ValueError('truncated')
a=json.loads(c['message']['content']);new=s
for v in a['patches']:
 if new.count(v['old'])!=1:raise ValueError('source mismatch')
 new=new.replace(v['old'],v['new'],1)
ast.parse(new);h.with_suffix('.original.py').write_text(s);p.write_text(new);h.with_suffix('.patch.json').write_text(json.dumps(a,ensure_ascii=False,indent=2));h.with_suffix('.receipt.json').write_text(json.dumps({'elapsed':time.monotonic()-t,'usage':d.get('usage'),'sha256':hashlib.sha256(new.encode()).hexdigest(),'authorship':'Local-model repair, mechanical application'},indent=2));print('Applied local-model drawing-transition repair',flush=True)
