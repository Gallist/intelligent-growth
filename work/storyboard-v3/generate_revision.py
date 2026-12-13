"""Local-model storyboard revision; preserves raw responses and provenance."""
import pathlib,json,urllib.request,time,hashlib,concurrent.futures,sys
R=pathlib.Path('$HOME/Downloads/ai视频/production/storyboard-iterations')
v=int(sys.argv[1]);out=R/f'V{v}';out.mkdir(exist_ok=True)
ref=json.loads((R/'reference-source.json').read_text())
# Coordinates observed from actual original MP4, scaled to 1280x720.
observations=[
'key_time2。人物[48,54,450,570]。唯一title五年，跳三回。左上坐标[550,160]字号64。次文这样断，很伤的。center[700,315]字号40米白。原关键帧没有其他图表、没有线、没有复利资产断了；别再重复标题。',
'key_time11.5。全屏blurred_speaker背景。title一个专业，五年作品。位于[96,80]字号60。专业卡center[171,356]宽142高200,kind card,label专业,sublabel大学,caption大学专业。五cover中心[355,356],[535,356],[715,356],[895,356],[1075,356]尺寸142x200,IDwork1..work5。小圆人物[1080,480,140,140]。本镜无连线。底部文字它们，只是六件孤立的事吗？center[640,575]字号38淡金。',
'key_time13。人物[48,54,450,570]。title我喜欢什么位于[550,170]字号60，米白。唯一另一text为就做什么？center[700,300]字号60淡金；无其他标题或节点。',
'key_time15.96。全屏blurred_speaker背景。title递进关系[96,80]字号60淡金。专业卡center[171,450]宽142高200,kind card,label专业,sublabel大学,caption大学专业。五cover中心[355,430],[535,410],[715,390],[895,370],[1075,350],宽142高200。小圆人物[1080,480,140,140]。连线应经过卡下方节点，不能穿图，links每条明确from_xy,to_xy：对应各节点中心x，y分别600/580/560/540/520/500。',
'key_time28.8。左人物[48,54,450,570]。title首个产品[550,110]字号58淡金。右清单文字anchor lm、x594，y250/314/378/442,size28；math/engineering/platform/product出现17.95/20.59/22.77/26.27。产品淡金其余灰白。同一行右侧text描述x790：抽象、建模/把知识用进真实问题/看懂商业运转分发/用已有理解去试错，size20灰白。连线用from_xy,to_xy指定x568，y250至442。无封面。',
'key_time33。左人物[48,54,450,570]。title用户聚焦[550,110]字号58淡金。右清单anchor lm、x594，y250/314/378/442/506/570,size28。产品暖色strike true，用户淡金，新机会34秒才出现，其他前四项appear29.4，用户appear32。links放x568沿y250..570。禁止cover冒充划线。',
'key_time40.01。保留左人物[48,54,450,570]。title再进一步[550,110]字号58淡金。右六dot中心[570,550],[655,517],[740,484],[825,451],[910,418],[995,385]，原身份按顺序，前五灰白末点淡金，按序连接。无封面珍珠，不可删人物。',
'key_time44.73。保留左人物[48,54,450,570]。title每个经历，都有价值。[550,110]字号48淡金。右六dot两行[590,300],[780,300],[970,300],[590,450],[780,450],[970,450]，原六ID，统一淡金，label米白，暂不连线。',
'key_time50.6。人物[0,0,0,0]。全屏blurred_speaker背景。title每个经历，一颗珍珠。[96,80]字号60米白，不能重复。只有六pearl，原六ID；center[135,340],[335,420],[535,470],[735,470],[935,420],[1135,340],尺寸80x80，米白标签。依次连线，49.58秒开始；结论连成自己的项链。center[640,580]字号46淡金，额外text。禁止cover。'
]
def post(path,data):
 req=urllib.request.Request('http://127.0.0.1:18080'+path,data=json.dumps(data,ensure_ascii=False).encode(),headers={'Content-Type':'application/json'})
 with urllib.request.urlopen(req,timeout=900) as f:return json.load(f)
def one(i):
 scene=ref['scenes'][i];p=out/f'shot-{i+1:02d}'
 review=json.loads((R/f'V{v-1}'/'visual-review.json').read_text())
 prompt='你是本地SenseNova模型，独立修订第%d镜复刻分镜。只返回紧凑JSON。以实际原V3画面观测为准。不要擅自升级设计。\n'%(i+1)
 prompt+='字段id,start,end,key_time,title,title_xy(左上坐标不是中心),title_size,title_color,background_kind(solid/blurred_speaker),speaker[x,y,w,h],speaker_shape(rounded/circle),nodes,links,motion。nodes每项id,label,x,y,w,h,kind(text/cover/card/dot/pearl),color,appear(全局绝对秒数)；可选size,anchor(mm中心/lm左中),strike布尔,sublabel,caption。links每项from,to及可选from_xy,to_xy(端点坐标)。最多12nodes。六稳定ID math,engineering,platform,product,user,opportunity，标签数学基础/工程经验/平台规则/产品尝试/用户理解/新的机会；封面ID仅work1..work5，专业卡IDuniversity。标题只用title字段画一次，不能再放同文字node。颜色仅#f2f1d9米白/#eee68c淡金/#a1a898灰白/#d89073暖色。画布1280x720，字幕y640..710自动添加。\n'
 prompt+='原分镜：'+json.dumps(scene,ensure_ascii=False,separators=(',',':'))+'\n实际看片观测：'+observations[i]
 prompt+='\n上一版实际问题：'+json.dumps(review['findings'].get(str(i+1),[]),ensure_ascii=False)
 prompt+='\n严格start='+str(scene['in'])+',end='+str(scene['out'])+'。此镜所有常驻节点appear不得晚于key_time；增量节点严格按观测时间。不要长段解释，仅motion一句记录过渡。'
 n=len(post('/tokenize',{'content':prompt})['tokens']);budget=min(2200,4096-n-100)
 if budget<1400:raise ValueError('Insufficient context for shot '+str(i+1))
 body={'model':'SenseNova-6.8-Code2Video','messages':[{'role':'user','content':prompt}],'temperature':.1,'max_tokens':budget,'chat_template_kwargs':{'enable_thinking':False}}
 p.with_suffix('.request.json').write_text(json.dumps(body,ensure_ascii=False,indent=2));t=time.monotonic();r=post('/v1/chat/completions',body);p.with_suffix('.response.json').write_text(json.dumps(r,ensure_ascii=False,indent=2));c=r['choices'][0]
 if c.get('finish_reason')=='length':raise RuntimeError('truncated '+str(i+1))
 raw=c['message']['content'].strip().removeprefix('```json').removeprefix('```').removesuffix('```').strip();d=json.loads(raw)
 if abs(d['start']-scene['in'])>.02 or abs(d['end']-scene['out'])>.02 or not d['start']<=d['key_time']<d['end']:raise ValueError('invalid clock')
 p.with_suffix('.json').write_text(json.dumps(d,ensure_ascii=False,indent=2));p.with_suffix('.receipt.json').write_text(json.dumps({'elapsed':time.monotonic()-t,'model':r['model'],'usage':r.get('usage'),'prompt_tokens_preflight':n,'sha256':hashlib.sha256(raw.encode()).hexdigest(),'authorship':'Unmodified parsed local-model output'},ensure_ascii=False,indent=2));print(json.dumps({'version':v,'shot':i+1,'elapsed':round(time.monotonic()-t,1)}),flush=True);return d
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool:boards=list(pool.map(one,range(9)))
(out/'storyboard.json').write_text(json.dumps({'version':v,'shots':boards,'status':'visual_review_required'},ensure_ascii=False,indent=2))
