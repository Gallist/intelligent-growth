import pathlib,json,time,urllib.request
p=pathlib.Path(__file__).resolve().parent/'v2'
raw=json.loads((p/'response.json').read_text())['choices'][0]['message']['content']
prompt='修正以下JSON，只输出完整JSON。根segments，每段必须都有source_start/source_end/headline/visual_kind/visual_labels，即talking_head也需visual_labels:[]。图卡可加label_times。同原片0–81.455顺序，标题<=12字。审稿问题尚未解决：原片13.58–19.00“很多人傻了，这还有关系？肯定喜欢什么做什么”误区桥梁仍全删；请选择一段完整保留使递进有对照。你现在三图卡总24.98秒/74.08=33.7%，不是人物主导约82%风格，选择两处最有解释价值的图卡，其余改真人，不只机械凑数。语义图卡要对应口播：数学23.38，工程师26.02，算法28.20；经历75.50、作品78.00、珍珠79.10、项链80.26。图文69.98才开始讲，不可提前把相关节点全亮。请自行取舍修正，返回完整所有段。\n'+raw
payload={'model':'SenseNova-6.8-Code2Video','messages':[{'role':'user','content':prompt}],'temperature':0.1,'max_tokens':1400,'stream':False}
(p/'repair-request.json').write_text(json.dumps(payload,ensure_ascii=False,indent=2));t=time.time()
req=urllib.request.Request('http://127.0.0.1:18081/v1/chat/completions',data=json.dumps(payload).encode(),headers={'Content-Type':'application/json'})
with urllib.request.urlopen(req,timeout=1200) as r:res=json.load(r)
(p/'repair-response.json').write_text(json.dumps(res,ensure_ascii=False,indent=2));(p/'repair-timing.json').write_text(json.dumps({'seconds':time.time()-t}));raw=res['choices'][0]['message']['content'];plan=json.loads(raw.strip().removeprefix('```json').removesuffix('```').strip());(p/'plan.json').write_text(json.dumps(plan,ensure_ascii=False,indent=2));print('repaired')
