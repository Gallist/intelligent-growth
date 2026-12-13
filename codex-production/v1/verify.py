import json,pathlib,subprocess,hashlib
root=pathlib.Path(__file__).resolve().parents[2];ff='$HOME/Downloads/ai视频/runtime/bin/ffmpeg';probe=ff.replace('ffmpeg','ffprobe');work=root/'outputs/codex-V1-work';qa=root/'codex-production/v1/qa';qa.mkdir(exist_ok=True)
plan=json.loads((root/'codex-production/v1/plan.json').read_text());clock=json.loads((work/'actual-clock.json').read_text());words=[w for s in json.loads((root/'source/transcript-corrected.json').read_text()) for w in s['words']];source=json.loads((root/'source/source-timeline.json').read_text())['source_path']
def call(args):return subprocess.check_output(args,text=True).strip()
def ffcall(args):return call([ff,'-hide_banner','-loglevel','error','-nostdin',*map(str,args)])
report={'audio_pcm_checks':[],'word_boundary_flags':[],'subtitle_flags':[]}
for s,c in zip(plan['segments'],clock['segments']):
 i=c['segment'];dur=c['output_end']-c['output_start'];samples=round(dur*48000)
 original=ffcall(['-ss',s['source_start'],'-i',source,'-map','0:a:0','-af',f'aresample=48000,apad,atrim=end_sample={samples},asetpts=PTS-STARTPTS','-c:a','pcm_s16le','-f','md5','-'])
 part=ffcall(['-i',work/f'part-{i:03}.mov','-map','0:a:0','-c:a','pcm_s16le','-f','md5','-'])
 refraw=subprocess.check_output([ff,'-v','error','-ss',str(s['source_start']),'-i',source,'-map','0:a:0','-af',f'aresample=48000,apad,atrim=end_sample={samples},asetpts=PTS-STARTPTS','-c:a','pcm_s16le','-f','s16le','-'])
 actualraw=subprocess.check_output([ff,'-v','error','-i',str(work/f'part-{i:03}.mov'),'-map','0:a:0','-c:a','pcm_s16le','-f','s16le','-'])
 report['audio_pcm_checks'].append({'segment':i,'samples':samples,'source_md5':original,'part_md5':part,'match':original==part,'common_prefix_match':refraw[:min(len(refraw),len(actualraw))]==actualraw[:min(len(refraw),len(actualraw))],'missing_bytes':len(refraw)-len(actualraw)})
 for edge in ['source_start','source_end']:
  t=s[edge];hits=[w for w in words if w['start']+0.02<t<w['end']-0.02]
  if hits:report['word_boundary_flags'].append({'segment':i,'edge':edge,'words':hits})
 middle=(c['output_start']+c['output_end'])/2
 ffcall(['-ss',middle,'-i',root/'outputs/codex-V1.mp4','-frames:v','1','-vf','scale=270:480','-y',qa/f'mid-{i:02}.png'])
subs=json.loads((work/'mapped-subtitles.json').read_text())
for a,b in zip(subs,subs[1:]):
 if a['end']>b['start']+0.001:report['subtitle_flags'].append({'overlap':[a,b]})
for s in subs:
 if not 0<=s['start']<s['end']<=clock['duration']+0.001:report['subtitle_flags'].append({'invalid':s})
report['probe']=json.loads(call([probe,'-v','error','-show_entries','format=duration,size:stream=codec_name,width,height,duration,nb_frames,sample_rate','-of','json',str(root/'outputs/codex-V1.mp4')]))
report['renderer_sha256']=hashlib.sha256((root/'codex-production/v1/renderer-snapshot/render.py').read_bytes()).hexdigest()
report['scope']='PCM consistency and ASR word boundaries checked; not a full human auditory review. Source captions only partially text-verified.'
(qa/'verification.json').write_text(json.dumps(report,ensure_ascii=False,indent=2))
ffcall(['-framerate','1','-i',qa/'mid-%02d.png','-vf','tile=5x2','-frames:v','1','-y',qa/'contact-sheet.png'])
print(json.dumps({'audio_matches':sum(c['match'] for c in report['audio_pcm_checks']),'segments':len(plan['segments']),'word_flags':len(report['word_boundary_flags']),'subtitle_flags':len(report['subtitle_flags'])}))
