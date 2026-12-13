from pathlib import Path
t=Path("xiaopu-native/template/src");s=(t/"KeyReelR09.tsx").read_text()
s=s.replace('import {ArticleZoom} from "./library/article-zoom/ArticleZoom";\n','')
s=s.replace('patchIndices=[0,1]','patchIndices=[0,1,2,3,4,5,6]')
# Carry the real 3D asset through the whole explanatory chain. The 2D prop used earlier is replaced by an exported actual still after render.
# Continuous camera shift follows the construction of boundary and four named sectors.
s=s.replace('const move=section;','const move=section;const zoom=p(f,15,54),reframe=p(f,91,63);')
s=s.replace('translate(${move*285}px,${-move*63}px) scale(${1-move*.18})','translate(${move*285+zoom*55}px,${-move*63-zoom*25}px) scale(${1.12-zoom*.12-reframe*.045-move*.18})')
s=s.replace('const q=p(f,starts[i],13);return <path','const q=p(f,starts[i],16);return <path')
s=s.replace('opacity={q*(.31-.13*p(f,starts[i]+15,12))}','opacity={q*(.44-.20*p(f,starts[i]+18,12))}')
# Evidence close-up from genuine article screenshot: explicit focus rectangle and aligned marker.
a=s.index('const Evidence:');b=s.index('const Cloud:',a)
s=s[:a]+'''const Evidence:React.FC=()=>{const f=useCurrentFrame(),close=f>=59,q=p(f,59,16),mark=p(f,68,15),caption=p(f,87,12);
 const scale=3.15+.17*p(f,59,86),left=120-410*scale,top=430-1138*scale;
 return <AbsoluteFill><Bg/>
 {!close?<>{image("key-r02/langchain-padded.png",60,-490,1430,1518,{transform:`rotate(-7deg) scale(${1.08+.05*p(f,0,58)})`,filter:"drop-shadow(12px 22px 19px #0004)"})}
 <G f={f} t={0} enter="info" d={18} drift={false}><TitleFX text="LangChain" x={860} y={490} size={202} font={FONT.didone} preset="ink" depth={3} glow={0} rot={-2}/><T text="做 Agent 框架的那家公司" x={1100} y={722} size={46} sx={.84}/></G></>:<>
 <Img src={staticFile("key-r02/langchain-padded.png")} style={{position:"absolute",left:left-25*q,top:top-25*q,width:1620*scale,height:1720*scale,objectFit:"fill",maxWidth:"none",filter:"brightness(.98) contrast(1.03)"}}/>
 <div style={{position:"absolute",left:left-25*q+410*scale-6,top:top-25*q+1138*scale-4,width:383*scale*mark+12,height:30*scale+8,background:"#efbf21",opacity:.65,mixBlendMode:"multiply"}}/>
 <div style={{position:"absolute",inset:0,background:"radial-gradient(ellipse at 47% 43%,transparent 36%,#262d3144 100%)",pointerEvents:"none"}}/>
 <div style={{position:"absolute",left:285,top:783,width:1330,height:133,background:"#e9e3ce",boxShadow:"7px 16px 25px #0003",opacity:caption,transform:`translateY(${(1-caption)*30}px) rotate(-1deg)`}}><T text="不是模型的部分，都是" x={28} y={27} size={75} sx={.83}/><TitleFX text="Harness" x={875} y={9} size={100} font={FONT.didone} preset="red" depth={2} glow={0}/></div>
 </>}
 </AbsoluteFill>};
'''+s[b:]
a=s.index('const Cloud:');b=s.index('const Data:',a)
s=s[:a]+'''const Cloud:React.FC=()=>{const f=useCurrentFrame();const items=[
 ["循环",145,132,9,92,"loop",232],["工具",645,255,25,64,"tools",165],["权限",127,403,42,97,"permission",236],["沙箱",680,505,57,77,"sandbox",182],["AGENTS.md",1155,526,73,73,"",425],["Skill",1560,105,95,90,"",228],["压缩",1570,765,124,88,"compact",210],["子 Agent",420,823,144,76,"sub-agent",329],["验收",1135,790,167,116,"verification",300]] as const;
 return <AbsoluteFill><Bg dark/>
 <div style={{position:"absolute",inset:0,background:"radial-gradient(ellipse at 60% 44%,#46423322,transparent 55%),repeating-linear-gradient(0deg,transparent 0px,transparent 108px,#716d5630 113px,transparent 126px)",filter:"blur(7px)",transform:`translateX(${f*.9}px)`}}/>
 <TitleFX text="Harness" x={1070} y={286} size={188} font={FONT.didone} preset="cream" depth={4} glow={.13} rot={-1}/>
 {items.map(([n,x,y,at,z,sub,w],i)=>{const q=e(f,at,10),active=1-p(f,at+9,17);return <div key={n} style={{position:"absolute",left:x,top:y,width:w,height:sub?z+55:z+32,opacity:q,transform:`perspective(1200px) translateY(${(1-q)*30}px) scale(${.9+.1*q}) rotate(${i%2?1.4:-1.5}deg)`,background:`linear-gradient(135deg,#534b39${active>.4?"":"aa"},#201e19 65%)`,boxShadow:`0 12px 22px #000b,0 0 ${active*18}px #d1b27155`,border:"1px solid #73664a66"}}>
 <div style={{position:"absolute",left:-10,top:-10,width:19,height:19,background:"#d3b467",transform:"rotate(45deg)",boxShadow:"0 0 14px #c9a357"}}/>
 <TitleFX text={n} x={14} y={6} size={z} sx={.84} font={/^[a-z]/i.test(n)?FONT.didone:FONT.song} preset="cream" depth={3} glow={0}/>
 {sub?<div style={{position:"absolute",left:19,bottom:7,fontFamily:FONT.didone,fontStyle:"italic",fontSize:21,color:"#c8b58a",opacity:.85}}>{sub}</div>:null}
 </div>})}
 </AbsoluteFill>};
'''+s[b:]
a=s.index('const Data:');b=s.index('const Doc:',a)
s=s[:a]+'''const Data:React.FC=()=>{const f=useCurrentFrame(),big=f>=110,q=p(f,152,46),count=Math.min(240,Math.max(1,Math.floor(1+239*q))),next=f>=212;return <AbsoluteFill><Bg dark={big&&!next}/>
 {next?<><T text="任务越来越大" x={68} y={63} size={78}/>{["会提问","会读材料","会搭工作台"].map((x,i)=><div key={x} style={{position:"absolute",left:260+i*500,bottom:110,width:420,height:240+i*200,background:"linear-gradient(#f5f0e2,#d2c7a8)",boxShadow:"10px 18px 23px #0003"}}><T text={x} x={45} y={55} size={72}/></div>)}</>:!big?<><div style={{position:"absolute",left:65,top:55,background:"#423d31",padding:"10px 18px",color:"#f4e6c0",fontFamily:FONT.sans,fontSize:32}}>METR · 任务时间跨度</div><T text="GPT-4 那时候" x={65} y={228} size={82} sx={.83}/>
 {image("key-r02/metr-chart.png",680,177,1170,730,{filter:"drop-shadow(7px 17px 16px #0003)",transform:`scale(${1+.025*p(f,0,109)})`})}
 <G f={f} t={65} enter="info" d={11} drift={false}><TitleFX text="4" x={75} y={370} size={382} preset="red" font={FONT.didone} glow={0} depth={3}/><T text="分钟" x={400} y={610} size={110} color={RED}/><T text="人类专家完成任务的耗时" x={75} y={815} size={34} sx={.86}/></G></>:<>
 <div style={{opacity:1-p(f,147,8)}}><T text="到了今年新测的模型" x={65} y={52} size={77} color={WHITE} sx={.86}/><T text="1 格 = 4 分钟" x={72} y={174} size={55} color="#d3ad6b" sx={.91}/></div>
 <div style={{opacity:e(f,149,10)}}>{image("key-r02/metr-chart.png",1420,63,448,290,{filter:"drop-shadow(0 14px 18px #0006)"})}<div style={{position:"absolute",left:75,top:34,fontFamily:FONT.song,color:WHITE,fontSize:72,fontWeight:800,display:"flex",alignItems:"baseline",gap:14}}>至少 <span style={{fontFamily:FONT.didone,color:"#d38936",fontSize:266,lineHeight:.92}}>16</span> 小时 <span style={{fontFamily:FONT.sans,fontSize:37,fontWeight:400,color:"#d2cebd",opacity:e(f,176,12)}}>≈ 240 个 4 分钟</span></div></div>
 <div style={{position:"absolute",left:95,top:325,display:"grid",gridTemplateColumns:"repeat(24, 66px)",gap:5}}>{Array.from({length:240},(_,i)=><div key={i} style={{height:52,background:i<count?(i===0?"#d18a35":"#b7af80"):"#22231f",border:"1px solid #6b655254",boxShadow:i<count?"inset 0 1px #f8eed955":undefined}}/>)}</div>
 <div style={{position:"absolute",left:97,top:910,color:"#bab5a5",fontFamily:FONT.sans,fontSize:25}}>按原片近似值示意 · METR 50% 成功率 · 16 小时以上测量不可靠</div>
 </>}</AbsoluteFill>};
'''+s[b:]
# Start the model title earlier and allow a more prominent full screen image, no crop outside.
s=s.replace('size={101} color={RED}','size={101} color={RED}')
(t/"KeyReelR09.tsx").write_text(s)

