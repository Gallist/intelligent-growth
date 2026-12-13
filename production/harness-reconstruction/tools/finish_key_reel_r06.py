import json,subprocess,re,math,os
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont
R=Path(__file__).resolve().parents[1]
T=R/'xiaopu-native/template';O=T/'out/key-reel-r06';FF=R/'binaries/ffmpeg';FP=R/'binaries/ffprobe'
src=R/'source/original.mp4';v=O/'visual.mp4';final=O/'harness-key-reel-r06.mp4'
clips=[('01 空间拆解',922,1036),('02 内循环与模型抽离',1036,1320),('03 外层治理',3737,3910),('04 原文聚焦',1320,1466),('05 动态排版',593,782),('06 数据表达',8605,8819),('07 流程动画',7168,7391)]
N=sum(b-a for _,a,b in clips)
def run(args,log=None):
 if log:
  with open(log,'w') as f:subprocess.run([str(x) for x in args],stdout=f,stderr=subprocess.STDOUT,check=True)
 else:subprocess.run([str(x) for x in args],check=True)
def probe(p):return json.loads(subprocess.check_output([str(FP),'-v','error','-show_streams','-show_format','-of','json',str(p)]))
q=probe(v);assert int(q['streams'][0]['nb_frames'])==N,(q['streams'][0]['nb_frames'],N)
# Original audio is extracted at original timeline intervals. Adjacent segments are joined
# without replacement, synthesis, pitch or speed changes. 10ms fades only at nonadjacent joins.
filters=[]
for i,(_,a,b) in enumerate(clips):
 d=(b-a)/30
 filters.append(f'[1:a]atrim=start={a/30:.9f}:end={b/30:.9f},asetpts=PTS-STARTPTS'+(f',afade=t=in:d=0.010' if i and clips[i-1][2]!=a else '')+(f',afade=t=out:st={d-.010:.9f}:d=0.010' if i<len(clips)-1 and clips[i+1][1]!=b else '')+f'[a{i}]')
filters.append(''.join(f'[a{i}]' for i in range(len(clips)))+f'concat=n={len(clips)}:v=0:a=1[audio]')
run([FF,'-y','-v','error','-threads','2','-i',v,'-i',src,'-filter_complex',';'.join(filters),'-map','0:v:0','-map','[audio]','-c:v','copy','-c:a','aac','-b:a','192k','-movflags','+faststart',final])
run([FF,'-v','error','-threads','2','-i',final,'-f','null','-'],O/'decode.log')
run([FF,'-hide_banner','-threads','2','-i',final,'-vf','blackdetect=d=0.2:pix_th=0.1,freezedetect=n=-50dB:d=2','-af','ebur128=peak=true','-f','null','-'],O/'qa.log')
q=probe(final);(O/'probe.json').write_text(json.dumps(q,indent=2))
log=(O/'qa.log').read_text()
nblack=len(re.findall(r'black_start:',log));nfreeze=len(re.findall(r'lavfi.freezedetect.freeze_start:',log))
qa={'duration':float(q['format']['duration']),'frames':int(q['streams'][0]['nb_frames']),'fps':q['streams'][0]['avg_frame_rate'],'width':q['streams'][0]['width'],'height':q['streams'][0]['height'],'size':int(q['format']['size']),'decode':'pass','black_events':nblack,'freeze_events':nfreeze,'audio':'original intervals, AAC re-encoded; 10ms fades at discontinuous joins; no synthesized voice','clips':[]}
sheet=Image.new('RGB',(960,7*290),(22,23,24));d=ImageDraw.Draw(sheet);font=ImageFont.truetype('/System/Library/Fonts/Supplemental/Arial.ttf',16)
at=0
for i,(name,a,b) in enumerate(clips):
 local=(b-a)*.75/30
 for j,(path,sec) in enumerate([(src,a/30+local),(final,at/30+local)]):
  out=O/f'frame-{i+1:02d}-{j}.jpg'
  run([FF,'-y','-loglevel','error','-ss',str(sec),'-i',path,'-frames:v','1','-vf','scale=480:270',out])
  sheet.paste(Image.open(out).convert('RGB'),(j*480,i*290+20));d.text((j*480+6,i*290),f'{i+1:02d} '+('REFERENCE' if j==0 else 'KEY REEL R06')+f' {sec:.2f}s',font=font,fill='white')
 qa['clips'].append({'name':name,'source_start':a/30,'source_end':b/30,'output_start':at/30,'output_end':(at+b-a)/30});at+=b-a
sheet.save(O/'comparison.jpg',quality=93)
run([FF,'-y','-v','error','-i',final,'-vf','fps=1/2,scale=320:180,tile=5x5:padding=4:margin=4','-frames:v','1','-update','1',O/'contact.jpg'])
(O/'qa-summary.json').write_text(json.dumps(qa,ensure_ascii=False,indent=2))
print(json.dumps(qa,ensure_ascii=False,indent=2))
print(log[log.rfind('Summary:'):])

