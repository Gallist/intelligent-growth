# coding: utf-8
import pathlib,json,urllib.request,ast,hashlib,time
R=pathlib.Path('$HOME/Downloads/ai视频/production/local-reproduction/model-code-r1');p=R/'sequence.py';(R/'repairs/sequence.original.py').write_text(p.read_text())
prompt='''重写你生成的sequence.py。实际调用speaker报ValueError，原因是你猜错公共接口。只返回完整Python代码，不要JSON。必须严格用已验证接口：
from core import background,speaker,caption,ease
background(fi:int,kind:str)->RGB Image
speaker(im,fi:int,box:[x,y,w,h],shape='rounded',opacity=1.0)->None，原位修改，不返回image
caption(im,t:float)->None，第二参数是秒数不是字幕文本
from graphics import draw_graphics
 draw_graphics(im,scene,t,positions=None)->None，positions是{id:[x,y]}。
同目录storyboard.json结构{'shots':[scene,...]}。scene含start,end,speaker数组,speaker_shape,background_kind,nodes；node含id,x,y等；没有positions字段，不要读假设字段。
输出render_frame(t)函数及必要辅助函数，返回1280x720 RGB。选择start<=t<end的scene，fi=min(1559,max(0,int(t*30)))；先background(fi,scene['background_kind'])，speaker(im,fi,scene['speaker'],scene['speaker_shape'],opacity)，再draw_graphics(im,scene,t,positions)，最后caption(im,t)。人物speaker[2]<=0或[3]<=0不画；42.14..47.32中46.2秒后淡出。相邻镜人物0.25秒淡入，不改构图。
关键原位对象过渡：start13.97的镜前0.8秒，university/work1..work5从start4.15镜各node坐标插值到本镜坐标；start36.87的镜前0.8秒从start29.4镜六稳定ID坐标插值到路径；start42.14镜前0.8秒从36.87镜到两行点；start47.32镜前1.8秒从42.14镜到项链。以nodes构建id->node查坐标，用ease钳制0..1插值，返回positions。不能检查scene间gap，它们连续gap0但仍需要镜内过渡。末镜人物不画。只写这些逻辑不加其他自由设计、不编码、不网络、不桌面操作。用Path(__file__).with_name('storyboard.json')读取。无需缓存图片、无需读SUBS，core已负责。简洁少于90行。'''
b={'model':'SenseNova-6.8-Code2Video','messages':[{'role':'user','content':prompt}],'temperature':.05,'max_tokens':1600,'chat_template_kwargs':{'enable_thinking':False}}
q=R/'repairs/sequence';q.with_suffix('.request.json').write_text(json.dumps(b,ensure_ascii=False,indent=2));t=time.monotonic()
with urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:18080/v1/chat/completions',data=json.dumps(b,ensure_ascii=False).encode(),headers={'Content-Type':'application/json'}),timeout=900) as f:d=json.load(f)
q.with_suffix('.response.json').write_text(json.dumps(d,ensure_ascii=False,indent=2));c=d['choices'][0]
if c.get('finish_reason')=='length':raise ValueError('sequence truncated')
s=c['message']['content'].strip().removeprefix('```python').removeprefix('```').removesuffix('```').strip()+'\n';ast.parse(s);p.write_text(s);q.with_suffix('.receipt.json').write_text(json.dumps({'elapsed':time.monotonic()-t,'usage':d.get('usage'),'sha256':hashlib.sha256(s.encode()).hexdigest(),'authorship':'Local-model regenerated after actual API mismatch; code fences only removed'},indent=2));print('Local-model sequence regenerated',flush=True)
