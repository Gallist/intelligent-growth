import pathlib,json,time,urllib.request,importlib.util
root=pathlib.Path(__file__).resolve().parent;out=root/'v2';out.mkdir(exist_ok=True)
v1=json.loads((root/'v1/plan.json').read_text())
# Read full sources; use an explicit compact evidence summary to fit current 4K service.
review=(root.parent/'reviews/local-V1.md').read_text();timeline=(root.parent/'source/source-timeline.md').read_text()
old=[{k:s[k] for k in ('source_start','source_end','headline','visual_kind')} for s in v1['segments']]
prompt='''你是本地剪辑导演。改进V1，输出完整JSON，仅根segments。每段字段source_start/source_end/headline/visual_kind/visual_labels，可加label_times（数组，与labels等长，相对本段秒数，递增且段内）。只用原片0–81.455秒，按源顺序不重叠，保留原声与完整语义。headline最多12中文字，labels最多6项，每项最多8字。visual_kind仅talking_head/steps/contrast/chain。
实片审稿65分：标题太长碰头像；“从数学到创业”图只有数学/工程师/算法，缺产品；所有节点同时亮不对应口播；删掉喜欢什么做什么的误区桥梁；后49秒全真人，尾部珍珠项链缺图解。请自己决定修法。保持人物为主，图卡集中解释真实关系，接近18%仅参考，不能只凑比例。图卡加准确label_times，标题范围须匹配本段内容。黑带/字号/换行/音频真峰由共用渲染器改。
标杆：近景真人约82%，黑底图卡18%；短标题，右上真实人物圆头像；分类/递进/流程逐项随原声出现。主线冲突→机制→例子→总结，不强套三种产品，不伪造业绩。
原片语句时间边界（字幕近似，勿在句中断）：
0–4.10五年跳三回这样断很伤形不成复利资产；4.30–13.20工作五年每年超级作品与大学专业这六件事什么关系；13.58–19.00很多人傻了这还有关系肯定喜欢什么做什么；19.24–23.15牛人六个东西递进关系；23.38–25.85大学数学；26.02–27.95大厂工程师；28.20–31.55知道大厂算法平台算法游戏规则；31.70–33.68创业第一个产品；33.80–36.35产品不性感折了；36.62–40.25又找到清晰用户聚焦；40.36–42.30又做新蓝海；42.66–47.40这个人是谁张一鸣王兴黄峥；47.66–53.15大学理工科强数学底蕴；53.32–56.70先去大厂黄峥Google；57.12–64.25连续创业基于原来理解再进一步；64.52–72.55抖音基于头条分发算法把图文进化视频；72.82–78.00牛人永远把过去每个经历；78.00–79.08当作品；79.10–80.18当珍珠；80.26–81.45连项链。
V1简表：'''+json.dumps(old,ensure_ascii=False,separators=(',',':'))
req=urllib.request.Request('http://127.0.0.1:18081/tokenize',data=json.dumps({'content':prompt}).encode(),headers={'Content-Type':'application/json'})
with urllib.request.urlopen(req) as r: count=len(json.load(r)['tokens'])
(out/'prompt.md').write_text(prompt);(out/'token-count.json').write_text(json.dumps({'prompt_content_tokens':count}));print('tokens',count,flush=True)
if count>1500:raise SystemExit('Prompt exceeds 1500')
payload={'model':'SenseNova-6.8-Code2Video','messages':[{'role':'user','content':prompt}],'temperature':0.2,'max_tokens':1300,'stream':False}
(out/'request.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2));t=time.time()
req=urllib.request.Request('http://127.0.0.1:18081/v1/chat/completions',data=json.dumps(payload).encode(),headers={'Content-Type':'application/json'})
with urllib.request.urlopen(req,timeout=1200) as r:response=json.load(r)
(out/'response.json').write_text(json.dumps(response,ensure_ascii=False,indent=2));(out/'timing.json').write_text(json.dumps({'seconds':time.time()-t}))
raw=response['choices'][0]['message']['content'];plan=json.loads(raw.strip().removeprefix('```json').removesuffix('```').strip());(out/'plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2));print('saved plan',flush=True)
