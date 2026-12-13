# coding: utf-8
from pathlib import Path
import ast,json,re,urllib.request,time,hashlib
r=Path('$HOME/Downloads/ai视频/production/local-reproduction/model-code-r1');h=r/'coda.py'
prompt='''你是本地SenseNova Code2Video。为原52秒V3独立重写最后42.14–52秒绘图模块coda.py。只返回完整Python代码，不读旧源码，不编码、不网络、不桌面。
接口render_coda(t)->RGB1280x720，使用实际core公共接口：background(fi:int,kind:str)->RGB；speaker(im,fi:int,box:[x,y,w,h],shape='rounded',opacity=1)->None原位改；caption(im,t:float)->None；font(size)->PIL字体；ease(x)->钳制smoothstep。from core import这些函数。可以用PIL.Image/ImageDraw、math、Path、functools缓存。ASSET_ROOT=Path('$HOME/Downloads/ai视频/production')，珍珠assets/pearl.png为RGBA，六标签固定数学基础/工程经验/平台规则/产品尝试/用户理解/新的机会。fi=min(1559,int(t*30))，先背景和人物，最后caption(im,t)。
以下是实际原片对照后的分镜元数据，必须保留每阶段，不能省成直接珍珠：
A 42.14–44.8：左人物box[48,54,450,570]。右六黄点两行，目标center x640/830/1020,y300/450。前0.7秒从原路径center(570+i*85,550-i*32)平滑移动到两行点。标题每个经历，都有价值。在[550,110] size46米白。点下25处标签size21米白。
B 44.8–47.32：人物退场，背景blurred_speaker。标题把经历，留下来。[92,68] size48米白。前0.7秒六点从两行展开到全幅center x140+i*198,y320+24*sin(i*1.6)，原标签不变不丢失。
C 47.32–48.42：同六点转成六张作品卡，标题把经历，变成作品。仍[92,68]size48。作品卡是淡米白小纸张、有三条灰绿笔记线，不是图片封面、不写泛称作品。每张由原点位置放大到114x96，按i*.025秒轻微错开。标签始终保留身份并位于center下61处。
D 48.42–49.58：同六张纸卡逐张收窄翻转成已有珍珠，按i*.035秒错开，各约.55秒；卡先由正常宽变窄，珍珠再由窄变正常88x88，不能一帧切换、不可同时整片消失。标题每个经历，一颗珍珠。在[92,68]size48米白。位置仍沿B的全幅点，不要提前成U形。
E 49.58–52：同六珍珠在1.1秒内由B位置平滑变成U形center x140+i*198,y300+170*sin(pi*i/5)。链是连续平滑U曲线，不是折线连接五段，随阶段进度由左到右逐渐揭示。珍珠和标签保留。结论连成自己的项链。在center[640,590] size40淡金，49.58开始渐显。50.8后底部center[640,657]size21显示职场复利（不擅自人物署名）。字幕仍由caption叠在676，注意结论不遮标签。
标题各阶段0.25秒柔和出现。所有a透明必须真正应用；RGBA图片放RGB画布须正确使用mask，尺寸正整数，缓存珍珠、不缓存全部人物帧。完整模块不超140行，简洁不要长注释。'''
b={'model':'SenseNova-6.8-Code2Video','messages':[{'role':'user','content':prompt}],'temperature':.1,'max_tokens':2300,'chat_template_kwargs':{'enable_thinking':False}};(r/'coda.py.request.json').write_text(json.dumps(b,ensure_ascii=False,indent=2));t=time.monotonic()
with urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:18080/tokenize',data=json.dumps({'content':prompt},ensure_ascii=False).encode(),headers={'Content-Type':'application/json'})) as f:n=len(json.load(f)['tokens'])
assert n+2300+100<=4096
with urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:18080/v1/chat/completions',data=json.dumps(b,ensure_ascii=False).encode(),headers={'Content-Type':'application/json'}),timeout=900) as f:d=json.load(f)
(r/'coda.py.response.json').write_text(json.dumps(d,ensure_ascii=False,indent=2));c=d['choices'][0]
if c.get('finish_reason')=='length':raise ValueError('coda truncated')
content=c['message']['content'].strip();m=re.search(r'```(?:python)?\s*\n(.*?)```',content,re.S);code=(m.group(1) if m else content).strip()+'\n';ast.parse(code);h.write_text(code);(r/'coda.py.receipt.json').write_text(json.dumps({'model':d['model'],'elapsed':time.monotonic()-t,'usage':d.get('usage'),'prompt_tokens_preflight':n,'sha256':hashlib.sha256(code.encode()).hexdigest(),'authorship':'Unmodified local-model coda implementation, fence only removed; runtime/visual review pending'},indent=2));print('Local-model coda module returned; actual review pending',flush=True)
