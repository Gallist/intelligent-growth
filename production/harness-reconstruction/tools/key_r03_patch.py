from pathlib import Path
import re
from PIL import Image,ImageDraw,ImageChops,ImageFilter
R=Path.cwd();T=R/'xiaopu-native/template';s=(T/'src/KeyReelR02.tsx').read_text()
s=s.replace('fontSize:title.length>3?48:81,fontWeight:900,letterSpacing:-3,transform:"scaleX(.86)"','fontSize:w<200?(title.length>2?41:50):(title.length>3?48:81),fontWeight:900,letterSpacing:w<200?-1:-3,whiteSpace:"nowrap",lineHeight:1.05,transform:"scaleX(.86)"')
s=s.replace('fontSize:22,color:"#75684d"','fontSize:w<200?17:22,whiteSpace:"nowrap",color:"#75684d"')
s=s.replace('cx=1020,cy=600,rx=290,ry=210','cx=1040,cy=600,rx=335,ry=226')
s=s.replace('orx=290+305*grow,ory=210+188*grow','orx=335+260*grow,ory=226+172*grow')
s=s.replace('cx-160,cy-185,320,292','cx-132,cy-155,264,246')
s=s.replace('w={151} h={99}','w={177} h={103}')
s=s.replace('x:1492,y:305','x:1520,y:296').replace('x:1512,y:833','x:1532,y:829').replace('x:511,y:842','x:534,y:829').replace('x:478,y:305','x:523,y:296')
s=s.replace('x={1450} y={260} size={190}','x={1805} y={260} size={157}')
s=s.replace('t={at} enter="info" d={10} drift={.08}','t={at} enter="pop" d={9} drift={false}')
s=s.replace('left:-100+(f*.6)','left:-110+(f*1.2)')
s=s.replace('["AGENTS.md",1150,521,72,49]','["AGENTS.md",1150,521,72,59]').replace('["验收",1020,840,161,87]','["验收",1020,780,158,89]')
s=s.replace('opacity:e(f,148,12)','opacity:e(f,148,11)')
s=s.replace('left:100,top:255,opacity:e(f,148,11)','left:100,top:107,opacity:e(f,148,11)')
s=s.replace('fontSize:132,lineHeight:.92','fontSize:215,lineHeight:.92')
s=s.replace('size={60} color={WHITE} sx={.88}/><T text="1 格 = 4 分钟" x={102} y={179} size={43} color="#caac68" sx={.9}/>','size={60} color={WHITE} sx={.88} o={1-e(f,146,10)}/><T text="1 格 = 4 分钟" x={102} y={179} size={43} color="#caac68" sx={.9} o={1-e(f,146,10)}/>')
s=s.replace('top:432,display:"grid"','top:369,display:"grid"')
s=s.replace('const f=useCurrentFrame(),shift=p(f,136,23),more=p(f,149,12)','const f=useCurrentFrame(),shift=p(f,136,11),more=p(f,143,12)')
s=s.replace('p(f,149+i*14,13)','p(f,[138,147,157,179][i],11)')
s=s.replace('p(f,149+i*14,15)','p(f,[138,147,157,179][i],11)')
s=s.replace('x={130+i*311} y={402} w={205} h={310}','x={130+i*311} y={381} w={237} h={342}')
s=s.replace('p(f,166,56)','p(f,149,73)')
# Preserve original car photograph for a genuinely coherent view; replace the floating wheel holes with dark shallow arch liners.
s=s.replace('key-r02/car-shell.png','key-r03/car-shell.png')
s=s.replace('const x=490-75*q,y=355-188*q,w=1050','const x=490-75*q,y=355-188*q,w=1050')
# make the semantic two words visible at their actual beat, not only in the last half-second
s=s.replace('h=p(f,83,22)','h=p(f,70,20)')
s=s.replace('T text="Harness" x={45} y={554} size={104}','T text="Harness" x={38} y={541} size={87}')
# compact subtitle line remains full-sized; never put test labels over the scene.
# Render only changed modules in a single continuous native composition.
s+='\nexport const patchIndices=[0,2,4,5,6];\nexport const patchDuration=patchIndices.reduce((sum,i)=>sum+clips[i].b-clips[i].a,0);\nexport const KeyReelPatch:React.FC=()=>{let start=0;return <AbsoluteFill>{patchIndices.map(idx=>{const v=clips[idx],a=start;start+=v.b-v.a;return <Sequence key={idx} from={a} durationInFrames={v.b-v.a} name={v.name}><Scene idx={idx}/><Caption idx={idx}/></Sequence>})}</AbsoluteFill>};\n'
(T/'src/KeyReelR03.tsx').write_text(s)
entry=(T/'src/key-r02-entry.tsx').read_text().replace('KeyReelR02,duration','KeyReelPatch,patchDuration').replace('./KeyReelR02','./KeyReelR03').replace('HarnessKeyR02','HarnessKeyPatch').replace('component={KeyReelR02} durationInFrames={duration}','component={KeyReelPatch} durationInFrames={patchDuration}')
(T/'src/key-r03-entry.tsx').write_text(entry)
o=T/'public/key-r03';o.mkdir(exist_ok=True)
car=Image.open(T/'public/library/props/ev-hatchback.webp').convert('RGBA');shell=Image.open(T/'public/key-r02/car-shell.png').convert('RGBA')
# Dark arch liners terminate at the cut plane; crop from one matching photo. This remains a 2.5-D illustration.
back=Image.new('RGBA',car.size,(0,0,0,0));d=ImageDraw.Draw(back)
d.ellipse((14,296,161,550),fill=(35,37,35,255));d.ellipse((422,309,655,608),fill=(32,34,32,255))
cut=Image.new('L',car.size,0);g=ImageDraw.Draw(cut);g.rectangle((0,0,1180,478),fill=255)
back.putalpha(ImageChops.multiply(ImageChops.multiply(back.getchannel('A'),car.getchannel('A')),cut))
back.alpha_composite(shell);back.save(o/'car-shell.png')
print('patch duration frames:',114+173+189+214+223)

