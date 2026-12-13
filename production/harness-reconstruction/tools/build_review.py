import json,re,html,subprocess,math
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
R=Path.cwd(); b=R/'workflow/05-storyboard'; qa=R/'workflow/11-final/qa'; board=b/'review-frames';board.mkdir(exist_ok=True)
shots=json.loads((b/'shots.json').read_text()); cues=json.loads((R/'workflow/03-voice/cues.json').read_text())
log=(qa/'scan.log').read_text(); freezes=[];start=None
for line in log.splitlines():
 m=re.search(r'lavfi.freezedetect.freeze_(start|end): ([0-9.]+)',line)
 if not m:continue
 if m[1]=='start':start=float(m[2])
 elif start is not None:freezes.append((start,float(m[2])));start=None
if start is not None:freezes.append((start,421.628005))
def overlap(a,b,c,d):return max(0,min(b,d)-max(a,c))
def speech_seconds(a,b):return sum(overlap(a,b,c['start'],c['end']) for c in cues)
fr=[]
for s in shots:
 a,b0=s['from'],s['to'];duration=b0-a
 s['board_frames']=[a+max(1,round(duration*.26)),min(12645,a+max(1,round(duration*.76)))]
 fr.extend(s['board_frames'])
fr=sorted(set(fr));mapframes={n:i+1 for i,n in enumerate(fr)}
expr='+'.join(f'eq(n,{n})' for n in fr)
for name,path in [('ref','source/original.mp4'),('r01','workflow/08-rough/harness-full-animatic-r01.mp4')]:
 subprocess.run([str(R/'binaries/ffmpeg'),'-y','-loglevel','error','-threads','2','-i',path,'-an','-vf',f"select='{expr}',scale=480:270",'-fps_mode','vfr','-q:v','3',str(board/f'{name}-%03d.jpg')],check=True)
 count=len(list(board.glob(f'{name}-*.jpg')))
 print(name,count,'/',len(fr),flush=True)
 assert count==len(fr),f'{name} frame count mismatch'
reviews=[]
for s in shots:
 fs=[{'start':round(max(s['start'],a),3),'end':round(min(s['end'],b0),3),'speech_overlap':round(speech_seconds(max(s['start'],a),min(s['end'],b0)),3)} for a,b0 in freezes if overlap(s['start'],s['end'],a,b0)>0.1]
 ss=sum(x['speech_overlap'] for x in fs)
 s['freeze_intervals']=fs;s['speech_during_freeze']=round(ss,3)
 s['boards']=[{'frame':n,'reference':f'review-frames/ref-{mapframes[n]:03d}.jpg','rebuilt':f'review-frames/r01-{mapframes[n]:03d}.jpg'} for n in s['board_frames']]
 if s['kind']=='live':
  s['review_state']='核对原片保留边界';s['next_action']='原画面保留区间需逐帧校核；不得改动原声。'
 elif ss>0.5:
  s['review_state']='退回：口播期间静止';s['next_action']='以口播语义锚点增加有信息增量的动作，复核入场/落定及音效时点；不能以无意义慢推遮盖。'
 else:
  s['review_state']='待精审：非最终通过';s['next_action']='逐帧检查主体尺度、字效、真实资产、转场连续性、语义卡点。'
 if s['kind']=='source':s['next_action']+=' 原文页已采集，仍需定位原片引用的具体段落并高亮。'
 if s['kind']=='car':s['next_action']+=' 车辆与发动机素材已替代矢量近似，但原片爆炸拆解尚未建立。'
 if s['kind']=='terminal':s['next_action']+=' 当前是明确标识的机制示意，须补真实终端录屏/证据。'
 if s['kind']=='compare':s['next_action']+=' 当前定性对照，原片数值及原始榜单须核查。'
 reviews.append(s)
(b/'reviews-r01.json').write_text(json.dumps(reviews,ensure_ascii=False,indent=2))
nback=sum(x['review_state'].startswith('退回') for x in reviews)
summary={'shot_count':len(shots),'review_frames_per_version':len(fr),'review_frames_total':len(fr)*2,'freeze_spans':len(freezes),'shots_requiring_motion_revision':nback,'speech_during_freeze_seconds':round(sum(s['speech_during_freeze'] for s in reviews),2)}
(qa/'shot-review-summary.json').write_text(json.dumps(summary,ensure_ascii=False,indent=2))
print(summary,flush=True)
def esc(x):return html.escape(str(x))
rows=[]
for s in reviews:
 pairs=''.join(f'<div class="pair"><div><small>原片 · {f["frame"]/30:.2f}s</small><img loading="lazy" src="{f["reference"]}"></div><div><small>R01 · {f["frame"]/30:.2f}s</small><img loading="lazy" src="{f["rebuilt"]}"></div></div>' for f in s['boards'])
 words=' · '.join(c['text'] for c in cues if c['id'] in s['cues'])
 rows.append(f'<article class="shot" id="{s["id"]}" data-state="{esc(s["review_state"])}"><div class="meta"><b>{s["id"]}</b><span>{s["start"]:.2f}–{s["end"]:.2f}s</span><button onclick="seek({s["start"]})">定位视频</button></div><h2>{esc(s["title"])}</h2><div class="tag">{esc(s["review_state"])} · 口播静止 {s["speech_during_freeze"]:.2f}s</div>{pairs}<p><b>镜头目的：</b>{esc(s["detail"])}</p><p><b>动作：</b>{esc(s["motion"])}</p><p><b>原音轨语义（ASR 草稿）：</b>{esc(words)}</p><p><b>复盘：</b>{esc(s["next_action"])}</p></article>')
page='''<!doctype html><html lang="zh"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Harness · R01 制作审核台</title><style>body{font:15px/1.65 -apple-system,BlinkMacSystemFont,"PingFang SC",sans-serif;background:#f1f1ed;color:#202321;margin:0}main{max-width:1240px;margin:auto;padding:36px 22px 70px}h1{font-size:36px;line-height:1.18;margin:6px 0 16px}h2{font-size:22px;margin:4px 0 8px}p{margin:6px 0}small,span{color:#6c726d}.eyebrow{font-size:12px;letter-spacing:.17em;color:#66766e}.stats,.videos,.pair{display:grid;grid-template-columns:1fr 1fr;gap:12px}.stats{grid-template-columns:repeat(4,1fr)}.stat,.shot{background:#fff;border:1px solid #dfdfd8;border-radius:12px;padding:18px}.stat strong{font-size:28px;display:block}.videos{margin:18px 0}video,img{width:100%;display:block;border-radius:5px;background:#151718}.shot{margin:18px 0}.meta{display:flex;gap:12px;align-items:center;font-size:13px}.tag{font-size:13px;color:#8c2836;margin-bottom:12px}.pair{margin-bottom:14px}.pair small{display:block;padding:4px 0}button,select{font:inherit;border:1px solid #ccd1c9;border-radius:7px;padding:6px 11px;background:#fff;cursor:pointer}.toolbar{display:flex;gap:12px;align-items:center;flex-wrap:wrap;margin:20px 0}#count{color:#69736b}.meta button{margin-left:auto}footer{font-size:13px;color:#737b73}@media(max-width:700px){.stats{grid-template-columns:1fr 1fr}.pair{gap:6px}main{padding:18px 10px}}</style><main><div class="eyebrow">PRIVATE LEARNING / PRODUCTION REVIEW</div><h1>Harness · 第一轮全片审核</h1><p>原音轨固定；89 个制作镜头；两套画面对照。R01 是低帧率全片预演，不是已通过成片。所有人物、声音与第三方资料仅供本机内部学习，不公开分发。</p>'''
page+=f'<div class="stats"><div class="stat"><small>镜头总数</small><strong>{len(shots)}</strong></div><div class="stat"><small>成对对照帧</small><strong>{len(fr)}</strong></div><div class="stat"><small>口播静止退回镜头</small><strong>{nback}</strong></div><div class="stat"><small>原声 SHA-256</small><strong>一致</strong></div></div>'
page+='<div class="videos"><div><small>标杆原片</small><video id="ref" controls preload="metadata" src="../../source/original.mp4"></video></div><div><small>重建 R01</small><video id="r01" controls preload="metadata" src="../08-rough/harness-full-animatic-r01.mp4"></video></div></div><div class="toolbar"><button onclick="both()">同步播放（仅 R01 有声）</button><button onclick="pauseBoth()">暂停</button><label>筛选 <select id="filter" onchange="filterShots()"><option value="">全部</option><option value="退回">口播静止退回</option><option value="待精审">待精审</option><option value="核对">原片人像</option></select></label><span id="count"></span></div>'+''.join(rows)
page+='''<footer>证据来自本机原始视频、实际渲染帧和客观扫描。逐帧质量/听审尚未通过；ASR 不是校对字幕。不得将此版本作为正式成片。</footer></main><script>const a=document.getElementById('ref'),b=document.getElementById('r01');a.muted=true;function seek(t){a.pause();b.pause();a.currentTime=t;b.currentTime=t;document.querySelector('.videos').scrollIntoView({behavior:'smooth'})}function both(){a.currentTime=b.currentTime;a.play();b.play()}function pauseBoth(){a.pause();b.pause()}function filterShots(){const v=document.getElementById('filter').value;let n=0;for(const x of document.querySelectorAll('.shot')){x.hidden=!!v&&!x.dataset.state.startsWith(v);if(!x.hidden)n++}document.getElementById('count').textContent=n+' 个镜头'}filterShots();</script></html>'''
(b/'review.html').write_text(page)
print('review page',b/'review.html')

