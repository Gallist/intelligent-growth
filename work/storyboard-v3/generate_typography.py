# coding: utf-8
from pathlib import Path
import json,urllib.request,re,ast,hashlib,time
r=Path('$HOME/Downloads/ai视频/production/local-reproduction/model-code-r3');h=r/'typography.py'
prompt='''只返回完整Python模块typography.py，给本地SenseNova视频V3用，不读旧render源码、不网络、不编码。只使用PIL.ImageFont和functools.lru_cache，不依赖fontTools。目标复用原工程已有SourceHanSerifSC Heavy字体，并逐字符回退，避免中文标点/ASCII方框。
SERIF='$HOME/Downloads/ai视频/production/assets/eva-ming.ttf'；SANS='/System/Library/Fonts/STHeiti Medium.ttc'。FreeType实测SERIF缺标点，不能整串盲用。
API draw_text(draw,xy,text,size,fill,anchor=None,serif=True)->None。draw是PIL.ImageDraw对象，原位绘字。size整数，fill可3/4通道tuple或颜色字符串，保留调用者alpha。每个字：serif=False直接SANS；serif=True优先SERIF，但用font.getmask(ch)与U+10FFFF的mask比较，若size和bytes完全相同则是缺字，回退SANS。空格不能画成方框。缓存字体(size,style)及字符选择(ch,size,serif)；不依赖字体cmap库。
排版：计算每字draw.textlength(ch,font=选中字font)并求总宽。xy水平锚若anchor首字母m则x减总宽/2，r则减总宽，l或None不减。逐字从左到右画，不能把m锚再次用于单字；单字锚用'l'+anchor第二字母（如mm->lm，mt->lt，lm->lm），anchor=None则仍None。y不做额外猜测，Pillow锚处理垂直位置。每字绘完x加其宽，不能复用上一个字宽。若text为空返回。draw.text传正确Pillow参数，不用textbbox，字体getmask的ImagingCore可bytes(mask)。函数不创建/返回新Image，不改draw背景。
额外API text_width(draw,text,size,serif=True)->float，用相同规则返回宽度，便于验收。模块小于85行，简洁。'''
b={'model':'SenseNova-6.8-Code2Video','messages':[{'role':'user','content':prompt}],'temperature':.05,'max_tokens':1300,'chat_template_kwargs':{'enable_thinking':False}};(r/'typography.py.request.json').write_text(json.dumps(b,ensure_ascii=False,indent=2));t=time.monotonic()
with urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:18080/v1/chat/completions',data=json.dumps(b,ensure_ascii=False).encode(),headers={'Content-Type':'application/json'}),timeout=900) as f:d=json.load(f)
(r/'typography.py.response.json').write_text(json.dumps(d,ensure_ascii=False,indent=2));c=d['choices'][0]
if c.get('finish_reason')=='length':raise ValueError('truncated')
x=c['message']['content'].strip();m=re.search(r'```(?:python)?\s*\n(.*?)```',x,re.S);code=(m.group(1) if m else x).strip()+'\n';ast.parse(code);h.write_text(code);(r/'typography.py.receipt.json').write_text(json.dumps({'elapsed':time.monotonic()-t,'usage':d.get('usage'),'sha256':hashlib.sha256(code.encode()).hexdigest(),'authorship':'Unmodified local-model original-typeface/fallback drawing module; fence removed'},indent=2));print('Local V3 typography module returned',flush=True)
