from pathlib import Path
p=Path("src/KeyReelR03.tsx")
s=p.read_text().replace('import {cues}', 'import {CarStage} from "./CarStage";\nimport {cues}')
start=s.index('const Car:');end=s.index('const Loop:',start)
s=s[:start]+'''const Car:React.FC=()=>{const f=useCurrentFrame(),q=p(f,35,45),h=p(f,79,18);return <AbsoluteFill><Bg/>
<T text="Agent" x={960} y={305} size={580} font={FONT.didone} align="c" color="#a19d91" o={.25} shadow="none"/>
<div style={{position:"absolute",left:110,top:118,width:1700,height:900}}><div style={{position:"absolute",left:310,top:590,width:960,height:140,background:"radial-gradient(ellipse,#2f2b232b,transparent 70%)"}}/><CarStage/></div>
<G f={f} t={34} enter="info" d={10} drift={false}><T text="Agent =" x={515} y={66} size={103} font={FONT.didone} shadow="soft"/></G>
<G f={f} t={45} enter="pop" d={10} drift={false}><div style={{position:"absolute",left:940,top:64,width:180,height:122,background:"#d3b77c",boxShadow:"5px 10px 12px #0002"}}/><T text="模型" x={958} y={74} size={85} sx={.86}/></G>
<G f={f} t={66} enter="info" d={12} drift={false}><T text="+" x={1140} y={83} size={88} font={FONT.didone}/><T text="Harness" x={1240} y={72} size={100} color={RED} font={FONT.didone}/></G>
<div style={{opacity:h}}><T text="Harness" x={70} y={484} size={101} color={RED} font={FONT.didone}/><EnBack text="everything else" x={90} y={608} size={29}/><T text="发动机 = 模型" x={1452} y={312} size={49} sx={.85}/><EnBack text="engine · model" x={1460} y={378} size={28}/><svg width="1920" height="1080" style={{position:"absolute"}}><path d="M426 565H472V742" fill="none" stroke={RED} strokeWidth="3"/><path d="M1520 392V510L1444 583" fill="none" stroke={I} strokeWidth="2"/></svg></div>
<div style={{position:"absolute",left:74,top:926,opacity:q,fontSize:28,color:"#656152",fontFamily:FONT.sans}}>三维概念示意</div></AbsoluteFill>};
'''+s[end:]
# Shared state: larger labels and broad contrast, preserve model card until it is out of frame.
s=s.replace('let intro=f<112, q=p(f,112,37),remove=p(f,152,62),red=p(f,219,30)','let intro=f<112, q=p(f,112,30),remove=p(f,152,63),red=p(f,226,24)')
s=s.replace('const positions=[[960,236],[1430,487],[960,839],[489,487]]','const positions=[[960,230],[1438,501],[960,804],[482,501]]')
s=s.replace('y={positions[i][1]-(i===0?remove*270:0)}','y={positions[i][1]-(i===0?remove*450:0)} w={i===0?295:323} h={191}')
s=s.replace('opacity={i===0?1-p(f,187,40):1}','opacity={i===0?1-p(f,204,31):1}')
s=s.replace('strokeWidth="5" pathLength="1"','strokeWidth="6" pathLength="1"')
# strengthen outer layer with meaningful quadrant reveal on actual concept terms, no constant drift.
s=s.replace('q=p(f,0,40),grow=p(f,0,43)','q=p(f,0,40),grow=p(f,0,43)')
needle='<ellipse cx={cx} cy={cy} rx={orx} ry={ory} fill="none" stroke={I} strokeWidth="5" opacity={q}/>'
s=s.replace(needle,needle+'''
{[0,1,2,3].map(i=>{const start=[99,117,135,151][i],reveal=p(f,start,14),a=-Math.PI/2+i*Math.PI/2,b=a+Math.PI/2;const pt=(x:number,y:number,t:number)=>[cx+x*Math.cos(t),cy+y*Math.sin(t)].join(" ");return <path key={i} d={`M${pt(orx,ory,a)} A${orx} ${ory} 0 0 1 ${pt(orx,ory,b)} L${pt(rx,ry,b)} A${rx} ${ry} 0 0 0 ${pt(rx,ry,a)} Z`} fill="#bc9e58" opacity={reveal*.14} stroke="#8d7543" strokeWidth="2"/>})}
<g opacity={p(f,44,16)*(1-p(f,91,12))}><path d="M1040 375V204 M1375 600H1630 M1040 826V991 M705 600H445" stroke="#9d8151" strokeWidth="4" strokeDasharray="10 10" /></g>''')
# crop tighter with actual definition larger, ensure foreground caption separate.
s=s.replace('focus={{x:400,y:1106,w:860,h:182}}','focus={{x:415,y:1104,w:690,h:166}}').replace('x:410,y:1138,w:383,h:30','x:410,y:1138,w:383,h:30')
s=s.replace('left:414,top:740,width:1100,height:147','left:350,top:750,width:1220,height:135').replace('x={435} y={765} size={62}','x={375} y={775} size={66}').replace('x={1118} y={753} size={80}','x={1112} y={765} size={85}')
# cloud semantic focal active words: use a directional light sweep restricted to the active card, not global drift
s=s.replace('const items=[','const items=[',1)
s=s.replace('left:-110+(f*1.2)','left:-110+(f*.35)')
s=s.replace('size={157} align="r"','size={181} align="r"')
s=s.replace('t={at} enter="pop" d={9} drift={false}','t={at} enter="info" d={12} drift={false}')
s=s.replace('background:"linear-gradient(#38352d,#1c1b17)"','background:`linear-gradient(135deg,rgba(175,139,66,${.36*Math.max(0,1-Math.abs(f-at-8)/16)}),#201e19 60%)`')
s=s.replace('depth={2} glow={0}/></G>)}','depth={3} glow={.22*Math.max(0,1-Math.abs(f-at-10)/20)}/></G>)}',1)
# Data: match actual source audio at 289.04 and 290.48 and 291.84. Grid show 4 min anchor, progressively fill from exact phrase.
s=s.replace('big=f>=110,q=p(f,151,47)','big=f>=110,q=p(f,151,62)')
s=s.replace('width:425,251','width:425,251')
s=s.replace('1405,62,425,251','1310,52,525,310')
s=s.replace('top:369,display:"grid"','top:388,display:"grid"')
s=s.replace('fontSize:215,lineHeight:.92','fontSize:250,lineHeight:.92')
# document first stage: larger words, make visual packet deliveries meaningful, place labels and separate cards
s=s.replace('x={130+i*311} y={381} w={237} h={342}','x={103+i*321} y={375} w={225} h={360}')
s=s.replace('left:100,top:107','left:100,top:107')
s=s.replace('const f=useCurrentFrame(),shift=p(f,136,11),more=p(f,143,12)','const f=useCurrentFrame(),shift=p(f,136,11),more=p(f,143,12)')
s=s.replace('<circle cx={126+1344*p(f,149,73)} cy="829" r="9" fill="#e0b64f" opacity={more}/>','{[0,1,2,3].map(i=>{const z=p(f,149+i*15,26),x=126+i*311+(1344-i*311)*z;return <circle key={i} cx={x} cy="829" r="10" fill="#e0b64f" opacity={more*p(f,149+i*15,6)*(1-p(f,172+i*15,6))}/>})}')
# Render all seven modules in a single composition, same timeline.
s=s[:s.index('export const patchIndices=')]
s=s.replace('KeyReelR02:React.FC','KeyReelR04:React.FC')
Path("src/KeyReelR04.tsx").write_text(s)
e=Path("src/key-r02-entry.tsx").read_text().replace("KeyReelR02","KeyReelR04").replace("HarnessKeyR02","HarnessKeyR04")
Path("src/key-r04-entry.tsx").write_text(e)

