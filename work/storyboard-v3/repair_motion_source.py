# coding: utf-8
import pathlib,json,urllib.request,ast,hashlib,time,sys
R=pathlib.Path('$HOME/Downloads/ai视频/production/local-reproduction/model-code-r1');name=sys.argv[1];p=R/name;old=p.read_text();hist=R/'repairs';hist.mkdir(exist_ok=True);prefix=hist/(name+'.r1');prefix.with_suffix('.original.py').write_text(old)
issues={
'graphics.py':'实际运行TypeError：title_color为#eee68c字符串，却tuple(int(c*ta) for c in ...)按字符运算，必须先解析CSS颜色为RGB（ImageColor），兼容原tuple。实际场景cover节点只有id work1..work5，无work字段，目前全默认work1，必须按id取对应素材。末镜scene.start47.32必须49.58秒后才连线，目前只看link.delay=end，JSON未给此字段，导致提前连。修这三个确定问题，不换设计，不重写全模块。',
'core.py':'人物约定是cover填满box，不拉伸。你定义了_cover却在speaker用s=min造成contain缩窄人物；speaker必须复用_cover(src,w,h)并按w,h蒙版粘贴在x,y，别改变box语义。背景当前0.7亮度*0.55混合过亮，相比实际参考大幅偏亮，按观测改低饱和源图与深绿以0.14轻混合，不再0.55，保持虚化。只修这两个问题，保留API与其他准确处。'}
prompt='修复你自己生成的本地视频绘图模块。只返回JSON对象{"patches":[{"old":"源中唯一的连续子串","new":"替换后完整子串"}]}，每个old必须逐字存在且仅出现一次，包含必要缩进。工具只机械替换，不替你编写逻辑。不要代码围栏，不返回整文件；保留接口，不缩略源码。\n问题证据：'+issues[name]+'\n当前完整源码：\n'+old
b={'model':'SenseNova-6.8-Code2Video','messages':[{'role':'user','content':prompt}],'temperature':.05,'max_tokens':1300,'chat_template_kwargs':{'enable_thinking':False},'response_format':{'type':'json_object'}}
(prefix.parent/(name+'.request.json')).write_text(json.dumps(b,ensure_ascii=False,indent=2));t=time.monotonic()
with urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:18080/v1/chat/completions',data=json.dumps(b,ensure_ascii=False).encode(),headers={'Content-Type':'application/json'}),timeout=900) as f:d=json.load(f)
(hist/(name+'.response.json')).write_text(json.dumps(d,ensure_ascii=False,indent=2));c=d['choices'][0]
if c.get('finish_reason')=='length':raise RuntimeError('patch truncated')
patch=json.loads(c['message']['content']);new=old
for item in patch['patches']:
 if new.count(item['old'])!=1:raise RuntimeError('nonunique/missing patch source')
 new=new.replace(item['old'],item['new'],1)
ast.parse(new);(hist/(name+'.patch.json')).write_text(json.dumps(patch,ensure_ascii=False,indent=2));p.write_text(new);(hist/(name+'.receipt.json')).write_text(json.dumps({'authorship':'Local-model generated and local-model repaired; root mechanical replacement only','original_sha256':hashlib.sha256(old.encode()).hexdigest(),'new_sha256':hashlib.sha256(new.encode()).hexdigest(),'elapsed':time.monotonic()-t,'usage':d.get('usage')},ensure_ascii=False,indent=2));print(json.dumps({'module':name,'patched':len(patch['patches']),'elapsed':round(time.monotonic()-t,1)}),flush=True)
