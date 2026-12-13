import pathlib,json,urllib.request,hashlib,time,concurrent.futures,shutil
R=pathlib.Path('$HOME/Downloads/ai视频/production/storyboard-iterations');O=R/'V4';O.mkdir(exist_ok=True)
issues={1:'原2秒开场背景为solid，title颜色米白#f2f1d9，title原文五年，跳三回。修这三个字段，其他准确处不改。',5:'原片28.8秒title必须首个产品，不是产品。背景solid。清单左轴线应为数学→工程→平台→产品三段，from_xy/to_xy的x都568，y分别250→314→378→442。当前math→d1等横向线穿过文字全部删掉，用正确三段replace_links替换；不要改nodes内容。',7:'误把人物框再次放进nodes做kind cover，这是重大错误并产生无效框。删除id为cover的节点，人物保留speaker字段。背景solid，其他准确node和连线保留。'}
review={'version':3,'status':'failed_targeted_repairs_required','reviewed_shots':list(range(1,10)),'findings':{str(i):[x] for i,x in issues.items()},'notes':['2/3/4/8/9关键帧语义和构图已大体对应，尚须运动起中末审查；不是全片通过。','6已正确保留人物、时序及产品划线，但缺少右列说明，后续细化。','包装工具默认免责声明曾与大标题叠加，已调整；虚化背景改为低饱和轻混合，减少偏红。']}
(R/'V3/visual-review.json').write_text(json.dumps(review,ensure_ascii=False,indent=2))
def post(path,body):
 with urllib.request.urlopen(urllib.request.Request('http://127.0.0.1:18080'+path,data=json.dumps(body,ensure_ascii=False).encode(),headers={'Content-Type':'application/json'}),timeout=600) as f:return json.load(f)
def one(i):
 src=R/'V3'/f'shot-{i:02d}.json';prior=json.loads(src.read_text());p=O/f'shot-{i:02d}'
 if i not in issues:
  shutil.copy2(src,p.with_suffix('.json'));p.with_suffix('.receipt.json').write_text(json.dumps({'authorship':'unchanged local model V3 output','source':str(src),'sha256':hashlib.sha256(src.read_bytes()).hexdigest()},indent=2));return prior
 prompt='只修当前本地模型分镜的已观察错误，准确部分保留。返回紧凑JSON补丁，只有set_fields(顶层字段覆盖对象)、remove_node_ids(删除node的id数组)、replace_links(可选，完整替换links数组)这几种操作。不返回整份分镜，不画新设计。补丁由工具机械应用，不会替你改设计。\n实际错误：'+issues[i]+'\n当前分镜：'+json.dumps(prior,ensure_ascii=False,separators=(',',':'))
 body={'model':'SenseNova-6.8-Code2Video','messages':[{'role':'user','content':prompt}],'max_tokens':800,'temperature':.05,'chat_template_kwargs':{'enable_thinking':False},'response_format':{'type':'json_object'}}
 p.with_suffix('.request.json').write_text(json.dumps(body,ensure_ascii=False,indent=2));t=time.monotonic();r=post('/v1/chat/completions',body);p.with_suffix('.response.json').write_text(json.dumps(r,ensure_ascii=False,indent=2));c=r['choices'][0]
 if c.get('finish_reason')=='length':raise ValueError('truncated patch')
 patch=json.loads(c['message']['content']);p.with_suffix('.patch.json').write_text(json.dumps(patch,ensure_ascii=False,indent=2))
 if not set(patch)<= {'set_fields','remove_node_ids','replace_links'}:raise ValueError('unknown patch operation')
 prior.update(patch.get('set_fields',{}));prior['nodes']=[n for n in prior['nodes'] if n['id'] not in patch.get('remove_node_ids',[])]
 if 'replace_links' in patch:prior['links']=patch['replace_links']
 p.with_suffix('.json').write_text(json.dumps(prior,ensure_ascii=False,indent=2));p.with_suffix('.receipt.json').write_text(json.dumps({'authorship':'Local V3 plus unmodified local-model JSON patch applied mechanically','source':str(src),'patch_sha256':hashlib.sha256(json.dumps(patch,ensure_ascii=False).encode()).hexdigest(),'elapsed':time.monotonic()-t,'usage':r.get('usage')},ensure_ascii=False,indent=2));print(json.dumps({'local_revision':4,'shot':i,'elapsed':round(time.monotonic()-t,1)}),flush=True);return prior
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:d=list(pool.map(one,range(1,10)))
(O/'storyboard.json').write_text(json.dumps({'version':4,'authorship':'Local-model patches, preserved local-model base','shots':d,'status':'visual_and_motion_review_required'},ensure_ascii=False,indent=2))
