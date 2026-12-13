from pathlib import Path
import json,time,urllib.request,re,sys
R=Path(__file__).resolve().parent;out=R/'v3';out.mkdir(exist_ok=True)
feedback=(R.parent/'reviews/local-V2.md').read_text()
prompt='''你是本机SenseNova剪辑导演，现根据已实际导出V2的审稿生成V3剪辑决策。只输出JSON，根segments。每段都有source_start/source_end/headline/visual_kind/visual_labels；图卡要label_times（相对段起点秒），talking_head的visual_labels为[]。不写注释或_note，不重复同一原声；source时序0–81.45，标题≤12中文字。visual_kind仅talking_head/steps/chain。steps是专业到产品三卡+下方产品节点，chain是珍珠连线（若标签含数学/工程师，公共渲染器自动用三卡关系）。四项以下标签，图卡标签需直接概括同段原声。保留开头、误区桥梁、递进机制和珍珠结尾，可适度删减但不切半句。原声不可改写。
已实际对标格掌门：真人全幅清洁近景约82%，解释图只在难理解关系处出现约18%；图卡近黑暖冷光、右上真实动态圆头像、上左短标题、胸前白字幕，逐节点同原声显现。A旧字幕/B清洁近景/C全图解三套实图已审，选B，禁止横黑条/模糊条。共享渲染器已固定这些视觉约束，但何处剪和用图由你决定，不由Codex代写。
真实源时间轴（秒）：0–4.1五年跳三回/断了伤/形不成复利；4.3–13.2工作五年每年一个超级作品/和大学专业六件事关系；13.58–19很多人说这还有关系？喜欢什么做什么；19.24–23.15牛人六件事递进；23.38–25.85大学数学；26.02–27.95大厂工程师；28.20–31.55算法和平台规则；31.70–35.50创业第一个产品不性感；35.76–36.35折了；36.62–42.30重新聚焦用户/新蓝海；42.66–47.40这个人是谁/张一鸣王兴黄峥；47.66–53.15理工科数学底蕴；53.32–56.70大厂/黄峥Google；57.12–64.25连续创业基于原来理解再进一步；64.52–69.80抖音基于头条分发算法又进一步；69.98–72.55图文进化成视频；72.82–78.00过去每段经历当作品；79.10–80.18当珍珠；80.26–81.45连项链。最后经历/作品/珍珠/项链准确源词起点75.50/78.00/79.10/80.26。
V2实际审稿：
'''+feedback
payload={'model':'SenseNova-6.8-Code2Video','messages':[{'role':'user','content':prompt}],'temperature':0.1,'max_tokens':1500,'stream':False,'chat_template_kwargs':{'enable_thinking':False}}
base='http://127.0.0.1:18080'
def post(path,value,timeout=1200):
 q=urllib.request.Request(base+path,data=json.dumps(value).encode(),headers={'Content-Type':'application/json'})
 with urllib.request.urlopen(q,timeout=timeout) as r:return json.load(r)
health=urllib.request.urlopen(base+'/health',timeout=5).read().decode();models=json.load(urllib.request.urlopen(base+'/v1/models',timeout=5));(out/'service-identity.json').write_text(json.dumps({'health':health,'models':models},ensure_ascii=False,indent=2))
tokens=post('/tokenize',{'content':prompt},30);n=len(tokens['tokens']);(out/'token-count.json').write_text(json.dumps({'prompt_tokens_without_template':n}));assert n<2400,n
(out/'prompt.md').write_text(prompt);(out/'request.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2));t=time.monotonic();res=post('/v1/chat/completions',payload);(out/'response.json').write_text(json.dumps(res,ensure_ascii=False,indent=2));(out/'timing.json').write_text(json.dumps({'seconds':time.monotonic()-t}));assert res['choices'][0]['finish_reason']=='stop'
raw=res['choices'][0]['message']['content'];blocks=re.findall(r'```(?:json)?\s*(.*?)```',raw,re.S);obj=json.loads(blocks[0] if blocks else raw);(out/'plan.json').write_text(json.dumps(obj,ensure_ascii=False,indent=2));print(out/'plan.json')
