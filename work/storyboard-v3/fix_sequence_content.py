# coding: utf-8
from pathlib import Path
import json,urllib.request,ast,hashlib,time
r=Path('$HOME/Downloads/ai视频/production/local-reproduction/model-code-r1');p=r/'sequence.py';old='    draw_graphics(im, scene, t, positions_for(t))';assert p.read_text().count(old)==1
prompt='''只返回JSON {"old":"    draw_graphics(im, scene, t, positions_for(t))","new":"替换该一行的完整多行Python块，保留四空格函数体缩进"}，不要整文件。
上下文：render_frame函数内已经有RGB im、深复制scene、秒数t；已有draw_graphics、positions_for、ease。只补原片两个确定内容，不更换已有布局。
A 在原draw_graphics调用之前，17.95<=t<36.87时根据最新已到时刻确定scene['title']：17.95数学、20.59工程师、22.77平台规则、26.27首个产品、31.09用户聚焦、34.83新的蓝海。使用给定六时间和原文，不改成focus字段；选择max已到索引。其他时间不改title。
B 保留原draw_graphics调用。
C 之后仅2.5<=t<4.15时，添加开场复利断裂强调：from PIL import Image,ImageDraw；from core import font；在独立RGBA透明层上绘text左上(550,410)复利资产，断了。字号43，淡金(238,230,140)，alpha=int(255*ease((t-2.5)/.35))；下方断开的两段线(555,505)到(750,505)淡金、(806,505)到(1145,505)灰绿(71,83,67)，中间暖色短斜杠(773,493)到(757,517)，线宽2，均用相同alpha。最后im.paste(layer,(0,0),layer)。不读取旧源、不改变任何音频、不用未定义函数、不要return。'''
b={'model':'SenseNova-6.8-Code2Video','messages':[{'role':'user','content':prompt}],'temperature':.05,'max_tokens':1100,'chat_template_kwargs':{'enable_thinking':False},'response_format':{'type':'json_object'}};h=r/'repairs/sequence-content';h.with_suffix('.request.json').write_text(json.dumps(b,ensure_ascii=False,indent=2));t=time.monotonic()
with urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:18080/v1/chat/completions',data=json.dumps(b,ensure_ascii=False).encode(),headers={'Content-Type':'application/json'}),timeout=600) as f:d=json.load(f)
h.with_suffix('.response.json').write_text(json.dumps(d,ensure_ascii=False,indent=2));c=d['choices'][0]
if c.get('finish_reason')=='length':raise RuntimeError('truncated')
a=json.loads(c['message']['content']);s=p.read_text();assert a['old']==old and s.count(old)==1;new=s.replace(old,a['new'],1);ast.parse(new);h.with_suffix('.original.py').write_text(s);p.write_text(new);h.with_suffix('.receipt.json').write_text(json.dumps({'elapsed':time.monotonic()-t,'sha256':hashlib.sha256(new.encode()).hexdigest(),'authorship':'Local-model original-content restoration; mechanical replacement; runtime pending'},indent=2));print('Applied local-model phase titles and opening emphasis',flush=True)
