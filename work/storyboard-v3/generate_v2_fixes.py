# coding: utf-8
from pathlib import Path
import json,ast,urllib.request,concurrent.futures,hashlib,time
r=Path('$HOME/Downloads/ai视频/production/local-reproduction/model-code-r2');hist=r/'repairs';hist.mkdir(exist_ok=True)
def lines(name,terms):
 s=(r/name).read_text();return '\n'.join(x for x in s.splitlines() if any(t in x for t in terms))
instructions={
'core.py':'''只修V1实际和原片的风格差异：人物Color饱和度0.8改0.72。字幕原片无背景胶囊，仅删除下面给定两条rounded_rectangle调用，保留bbox测量、字幕字号/位置和text调用。不改任何其他函数/常量。'''+lines('core.py',['ImageEnhance.Color(sp)','d.rounded_rectangle']),
'graphics.py':'''只修入场可读性和路径标签间距：_fade默认dur从0.35改0.18，真实动作仍平滑；title的ta调用从start,0.3改scene.get('title_start',start),0.2；默认字号这行后新增：if kind=='dot' and 36.87<=t<42.14: size=17；保留已有其他默认字号和显式size。只改下方精确行，不改图形/颜色/坐标。'''+lines('graphics.py',['def _fade(','ta = _fade(t, start','size = node.get(']),
'coda.py':'''只修纸卡翻转时高度错误及人物明暗：card增加可选参数xscale=1.0，仅宽度乘xscale、高度仍96*s。原C阶段s代表整体长大，不变；D阶段纸卡翻转调用改card(im,c[i],1.0,xscale=1-2*p)，宽缩窄而高度保持96，不再上下也缩小。stageA人物speaker调用补opacity=.85，实际core接口第5个参数opacity，保留原box和shape。只改下方4行，保留其他逻辑。'''+lines('coda.py',['def card(','w, h = max(1, int(114','card(im, c[i], 1 - 2 * p)','speaker(im, fi, [48']),
'sequence.py':'''只修人物压暗和开场标题过慢：op=scene.get这行后，若17.95<=t<42.14，op乘.78，保留其他透明度逻辑和speaker原位API；scene['start']==0分支里在for之前新增scene['title_start']=-0.2，供graphics标题用，让第0帧标题已经可读。不要更改scene.start，也不修改全局SHOTS。把给定if scene...和for两行作为一个old片段，新增行缩进8空格；op片段新增if缩进8，乘法行12。只这两处。'''+lines('sequence.py',["if scene['start'] == 0:","op = scene.get('opacity'"])
}
def one(name):
 s=(r/name).read_text();prompt='你是本地SenseNova，继续修自己的V1代码到V2。只返回JSON {"patches":[{"old":"唯一逐字源片段","new":"替换代码"}]}，不重写整文件。每个old必须保持精确缩进且只出现一次。删除某行时new为空字符串。\n'+instructions[name]
 if name=='sequence.py':prompt+='\n真实开场原片段：\n'+s[s.index("    if scene['start'] == 0:"):s.index("    if abs(scene['start'] - 12.05)")]
 b={'model':'SenseNova-6.8-Code2Video','messages':[{'role':'user','content':prompt}],'temperature':0,'max_tokens':1000,'chat_template_kwargs':{'enable_thinking':False},'response_format':{'type':'json_object'}};h=hist/name;h.with_suffix('.request.json').write_text(json.dumps(b,ensure_ascii=False,indent=2));t=time.monotonic()
 with urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:18080/v1/chat/completions',data=json.dumps(b,ensure_ascii=False).encode(),headers={'Content-Type':'application/json'}),timeout=600) as f:d=json.load(f)
 h.with_suffix('.response.json').write_text(json.dumps(d,ensure_ascii=False,indent=2));c=d['choices'][0]
 if c.get('finish_reason')=='length':raise RuntimeError(name+' truncated')
 a=json.loads(c['message']['content']);new=s
 for v in a['patches']:
  if new.count(v['old'])!=1:raise RuntimeError(name+' source mismatch')
  new=new.replace(v['old'],v['new'],1)
 ast.parse(new);h.with_suffix('.original.py').write_text(s);(r/name).write_text(new);h.with_suffix('.receipt.json').write_text(json.dumps({'authorship':'Local-model V2 patches mechanically applied; actual visual/runtime tests pending','elapsed':time.monotonic()-t,'usage':d.get('usage'),'sha256':hashlib.sha256(new.encode()).hexdigest()},indent=2));print(json.dumps({'v2_module':name,'elapsed':round(time.monotonic()-t,1)}),flush=True)
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:list(pool.map(one,instructions))
print('Local V2 fixes returned; render-frame gate pending',flush=True)
