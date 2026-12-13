from pathlib import Path
t=Path("xiaopu-native/template/src")
s=(t/"KeyReelR11.tsx").read_text().replace("CarStageR09","CarStageR13").replace("KeyReelR11","KeyReelR13").replace("KeyReelPatchR11","KeyReelPatchR13")
# Simplify backgrounds and add paper edge detail, same visual family in every shot.
s=s.replace('radial-gradient(ellipse at 45% 40%,#f8f6ef 0%,#e6e2d9 58%,#bab6ab 100%)','radial-gradient(ellipse at 46% 42%,#f5f2e9 0%,#e8e5dc 58%,#c6c1b7 100%)')
s=s.replace('opacity:dark?.1:.25','opacity:dark?.13:.35')
s=s.replace('boxShadow:"9px 20px 25px #39312430,0 3px 7px #0002"','boxShadow:"-9px 16px 18px #30281d40,0 2px 3px #0002,inset 0 1px #ffffff99",border:"1px solid #d9d0bb80"')
s=s.replace('fontSize:w<200?(title.length>2?41:50):(title.length>3?48:81)','fontSize:w<200?(title.length>2?43:60):(title.length>3?48:91)').replace('transform:"scaleX(.86)"','transform:"scaleX(.78)"',1)
a=s.index("const Caption:");b=s.index("const Car:",a)
s=s[:a]+'''const captionTracks:Array<Array<[number,string]>>=[
 [[0,"先给一个公式"],[25,"Agent 等于模型加 Harness"]],
 [[0,"第四期咱们拆过 Agent"],[53,"大脑、指令、工具、记忆"],[115,"再转成一个循环"],[148,"现在把大脑，也就是模型，拿出来"],[223,"剩下的，全是 Harness"]],
 [[0,"所以外面还得再包一层"],[41,"这一层我习惯分成四样"],[98,"约束、告知、验证、纠正"]],
 [[0,"做 Agent 框架的 LangChain"],[51,"说得更直接"],[82,"不是模型的部分，都是 Harness"]],
 [[0,"循环、工具、权限、沙箱"],[74,"AGENTS.md、Skill、压缩、子 Agent、验收"]],
 [[0,"GPT-4 那时候"],[30,"AI 能独立搞定的任务"],[68,"人干只要 4 分钟"],[106,"到了今年新测的模型"],[152,"已经是至少 16 个小时"]],
 [[0,"现在再回头看 Codex"],[40,"那 270 多行说明"],[76,"规矩、窍门、检查的要求"],[130,"每一轮都得重新递给模型一遍"]]
];
const Caption:React.FC<{idx:number}>=({idx})=>{const f=useCurrentFrame(),a=clips[idx].a+f;const track=captionTracks[idx];const line=[...track].reverse().find(x=>f>=x[0])?.[1];const txt=line||cues.find(x=>a>=x.from&&a<x.to)?.text||"";return txt?<div style={{position:"absolute",bottom:29,left:0,right:0,textAlign:"center",zIndex:90}}><span style={{display:"inline-block",maxWidth:1700,fontFamily:FONT.sans,fontWeight:500,fontSize:48,color:"#fff",background:"#20201dc4",padding:"6px 15px",borderRadius:3,lineHeight:1.2}}>{txt}</span></div>:null};
'''+s[b:]
# Car silhouette and actual annotation; formula words appear at spoken anchors.
s=s.replace('x={960} y={305} size={580}','x={960} y={320} size={570}')
s=s.replace('left:110,top:118,width:1700,height:900','left:105,top:100,width:1700,height:956')
s=s.replace('left:310,top:590,width:960,height:140','left:270,top:660,width:800,height:100')
s=s.replace('t={55} enter="pop"','t={58} enter="pop"').replace('t={75} enter="info"','t={80} enter="info"')
s=s.replace('x={515} y={66} size={103}','x={470} y={67} size={105}').replace('left:940,top:64,width:180','left:900,top:64,width:180').replace('x={958} y={74}','x={918} y={74}').replace('x={1140} y={83}','x={1098} y={83}').replace('x={1240} y={72}','x={1190} y={72}')
a=s.index('<div style={{opacity:h}}>');b=s.index('<div style={{position:"absolute",left:74,top:926',a)
s=s[:a]+'''<div style={{opacity:h}}><T text="Harness" x={49} y={544} size={110} color={RED} font={FONT.didone} grain={.22}/><EnBack text="everything else" x={60} y={651} size={31}/><T text="发动机 = 模型" x={1510} y={314} size={55} sx={.78}/><EnBack text="the engine · the model" x={1510} y={382} size={27}/><svg width="1920" height="1080" style={{position:"absolute"}}><path d="M455 542 H491 V796 H455 M491 646 H426" fill="none" stroke={RED} strokeWidth="2.5" opacity=".72"/><path d="M1618 415V488L1440 652" fill="none" stroke={I} strokeWidth="2.5"/><circle cx="1440" cy="652" r="4" fill={I}/></svg></div>
'''+s[b:]
# Preserve original recall then transition using actual four card timing.
s=s.replace('if(intro)return <Freeze frame={113}><Car/></Freeze>;','if(intro){const move=p(f,31,22);return <AbsoluteFill><div style={{position:"absolute",inset:0,transformOrigin:"52% 48%",transform:`scale(${1+.055*move}) translateX(${-30*move}px)`}}><Freeze frame={113}><Car/></Freeze></div></AbsoluteFill>;}')
s=s.replace('const cx=960,cy=568,rx=420,ry=286','const cx=960,cy=556,rx=445,ry=283')
s=s.replace('tx:960,ty:237','tx:960,ty:245').replace('tx:1365,ty:500','tx:1400,ty:515').replace('tx:555,ty:500','tx:520,ty:515').replace('tx:960,ty:803','tx:960,ty:808')
s=s.replace('w=lerp(866,brain?284:312,local),h=lerp(400,184,local)','w=lerp(866,brain?285:338,local),h=lerp(400,218,local)')
s=s.replace('boxShadow:"5px 16px 22px #201b1538,0 2px 4px #0003"','boxShadow:"-11px 19px 20px #201b1540,0 2px 4px #0003,inset 0 1px #fff9",border:"1px solid #d6cbb880"')
s=s.replace('top:lerp(32,16,local)','top:lerp(32,15,local)').replace('fontSize:lerp(108,100,local)','fontSize:lerp(108,131,local)').replace('transform:"scaleX(.85)"','transform:"scaleX(.73)"').replace('top:lerp(157,133,local)','top:lerp(157,163,local)')
s=s.replace('size={154} font={FONT.didone} preset="red" depth={2} glow={0}','size={181} font={FONT.didone} preset="red" depth={3} glow={0} sx={.76}')
# Enlarge and separate inner tools; engine no longer touches top cards. Actual concept starts.
s=s.replace('divisions=[36,51,43,65],starts=[99,116,132,146]','divisions=[36,51,43,65],starts=[98,116,130,143]')
s=s.replace('["看图","vision",830,395],["上网","web",1100,381],["跑命令","shell",1310,574],["改文件","edit",960,807],["列计划","plan",625,582]','["看图","vision",800,365],["上网","web",1118,365],["跑命令","shell",1318,591],["改文件","edit",960,824],["列计划","plan",602,591]')
s=s.replace('cx-153,cy-230,305,286','cx-147,cy-158,294,282')
s=s.replace('w={150} h={96}','w={174} h={115}')
s=s.replace('fill="#bfa057" opacity={q*(.44-.20*p(f,starts[i]+18,12))}','fill="#bfa057" opacity={q*(.23-.10*p(f,starts[i]+18,12))}')
s=s.replace('["约束","constraints",-Math.PI/2,1355,250],["告知","context",0,1490,860],["验证","verification",Math.PI/2,438,860],["纠正","correction",Math.PI,542,250]','["约束","constraints",-Math.PI/2,1425,245],["告知","context",0,1515,860],["验证","verification",Math.PI/2,430,860],["纠正","correction",Math.PI,500,245]')
s=s.replace('filter:`blur(${Math.sin(section*Math.PI)*5}px)`','filter:`blur(${Math.sin(section*Math.PI)*1.8}px)`')
# Align original highlighted sentence and Chinese translation as a single inline strip.
s=s.replace('mark=p(f,68,15),caption=p(f,87,12)','mark=p(f,82,19),caption=p(f,104,12)')
a=s.index('<div style={{position:"absolute",left:285,top:783');b=s.index('</>}',a)
s=s[:a]+'''<div style={{position:"absolute",left:300,top:769,width:1320,height:135,background:"linear-gradient(180deg,#f1ead5,#e5dcc4)",boxShadow:"-5px 12px 19px #0003",opacity:caption,transform:`translateY(${(1-caption)*24}px) rotate(-.7deg)`,display:"flex",alignItems:"center",justifyContent:"center",gap:24,whiteSpace:"nowrap"}}><span style={{fontFamily:FONT.song,fontWeight:900,fontSize:76,letterSpacing:-3,color:I}}>不是模型的部分，都是</span><span style={{fontFamily:FONT.didone,fontWeight:900,fontSize:102,letterSpacing:-3,color:RED}}>Harness</span></div>
 '''+s[b:]
# Word cards: vary typographic scale/contrast; fix width to fit labels, use existing asset typography.
s=s.replace('["AGENTS.md",1155,526,74,74,"",440]','["AGENTS.md",1132,514,74,71,"",454]').replace('["Skill",1560,105,111,92,"",228]','["Skill",1544,105,111,98,"",258]').replace('["压缩",1570,765,126,91,"compact",220]','["压缩",1544,734,126,94,"compact",235]').replace('["子 Agent",420,823,145,78,"sub-agent",340]','["子 Agent",365,770,145,82,"sub-agent",354]').replace('["验收",1135,790,165,118,"verification",305]','["验收",1090,795,165,118,"verification",310]')
s=s.replace('left:1055,top:280','left:1057,top:281').replace('fontSize:190,letterSpacing:-8','fontSize:187,letterSpacing:-6').replace('textShadow:"4px 7px 0 #897b5f88,9px 14px 12px #0008"','textShadow:"2px 2px #fff4,4px 7px 0 #897b5f88,9px 14px 12px #0008"')
s=s.replace('background:`linear-gradient(135deg,rgba(165,144,96,${.13+.42*light}),#25221b 72%)`','background:`linear-gradient(135deg,rgba(165,144,96,${.10+.32*light}),#25221b 72%)`')
# Chart crop exact ratio; circle actual GPT-4 point, then draw one shared unit into 240. Sequential title states do not overlap.
a=s.index('const Data:');b=s.index('const Doc:',a)
s=s[:a]+'''const Data:React.FC=()=>{
 const f=useCurrentFrame(),big=f>=106,q=p(f,173,33),count=Math.min(240,Math.max(1,Math.floor(1+239*q)));
 const mark=p(f,73,13),unit=p(f,106,12),num=p(f,173,9),previous=1-p(f,156,9);
 const chart=(x:number,y:number,w:number,small=false)=><div style={{position:"absolute",left:x,top:y,width:w,height:w*575/1130,background:"white",boxShadow:"6px 13px 17px #0003",border:"2px solid #b89a64"}}>
 <Img src={staticFile("key-r02/metr-chart.png")} style={{width:"100%",height:"100%",display:"block"}}/>
 <svg width="100%" height="100%" viewBox="0 0 1130 575" style={{position:"absolute",inset:0}}>{small?<><path d="M135 118H1041" stroke="#b31232" strokeDasharray="10 6" strokeWidth="3" opacity=".75"/><circle cx="1041" cy="115" r="19" fill="none" stroke="#b31232" strokeWidth="5"/></>:<g opacity={mark}><circle cx="658" cy="312" r="20" stroke="#b31232" strokeWidth="5" fill="none"/><path d="M638 332L591 382" stroke="#b31232" strokeWidth="3" /></g>}</svg></div>;
 return <AbsoluteFill><Bg dark={big}/>
 {!big?<><div style={{position:"absolute",left:74,top:67,fontFamily:FONT.sans,fontWeight:600,fontSize:30,color:"#655b49",letterSpacing:2}}>METR · 任务时间跨度</div><T text="GPT-4 那时候" x={72} y={210} size={91} sx={.83}/>{chart(645,219,1210)}
 <G f={f} t={82} enter="info" d={9} drift={false}><TitleFX text="4" x={80} y={360} size={350} preset="red" font={FONT.didone} glow={0} depth={3} sx={.88}/><T text="分钟" x={392} y={580} size={108} color={RED}/><T text="人类专家完成任务的耗时" x={78} y={802} size={37} sx={.9}/></G></>:<>
 <div style={{position:"absolute",left:84,top:72,opacity:previous}}><T text="到了今年新测的模型" x={0} y={0} size={82} sx={.82} color={WHITE}/><T text="1 格 = 4 分钟" x={6} y={122} size={53} color="#d5b376" sx={.93}/></div>
 <div style={{position:"absolute",left:84,top:35,opacity:num,transform:`translateY(${(1-num)*17}px)`,fontFamily:FONT.song,color:WHITE,display:"flex",alignItems:"baseline",gap:17,whiteSpace:"nowrap"}}><span style={{fontSize:72,fontWeight:800}}>至少</span><span style={{fontFamily:FONT.didone,fontSize:240,fontWeight:900,lineHeight:1,color:"#e58933",textShadow:"2px 4px #9a4e15"}}>16</span><span style={{fontSize:84,fontWeight:900}}>小时</span><span style={{fontFamily:FONT.sans,fontSize:36,marginLeft:8,color:"#cec5af",opacity:p(f,194,10)}}>≈ 240 个 4 分钟</span></div>
 {chart(1325,64,510,true)}
 <div style={{position:"absolute",left:87,top:359,display:"grid",gridTemplateColumns:"repeat(24,66px)",gap:6,opacity:unit}}>{Array.from({length:240},(_,i)=><div key={i} style={{height:47,background:i<count?(i===0?"#e18a38":"#c2b587"):"#20211e",border:"1px solid #6a64504a",boxSizing:"border-box",boxShadow:i<count?"inset 0 1px #f8eed966":undefined}}/>)}</div>
 <div style={{position:"absolute",left:92,top:915,color:"#c7c0ab",fontFamily:FONT.sans,fontSize:27}}>按原片近似值示意 · 50% 成功率 · 超过 16 小时的测量不可靠</div>
 </>}
 </AbsoluteFill>;
};
'''+s[b:]
# Paper document: no tabs overlap, motion enters actual model rather than a detached baseline arrow.
a=s.index('const Flow:');b=s.index('const Scene:',a)
s=s[:a]+'''const Flow:React.FC=()=>{
 const f=useCurrentFrame(),shift=p(f,130,13),rules=["规矩","窍门","检查"],rounds=[137,157,176],targetX=1580,targetY=595;
 const recv=rounds.map(t=>p(f,t+21,7)*(1-p(f,t+30,7)));
 return <AbsoluteFill><Bg dark/>
 <div style={{position:"absolute",inset:0,opacity:1-shift,transform:`translateX(${-90*shift}px)`}}>
 <T text="Codex 给模型的说明" x={82} y={215} size={87} color={WHITE} sx={.83}/>
 <G f={f} t={44} enter="info" d={13} drift={false}><TitleFX text="270+" x={82} y={368} size={282} font={FONT.didone} preset="gold" glow={0} depth={3} sx={.78}/><T text="行" x={760} y={572} size={97} color={WHITE}/></G>
 <div style={{position:"absolute",left:1060,top:122,transform:`rotate(${-4+4*p(f,65,21)}deg)`,transformOrigin:"50% 50%"}}><Doc x={0} y={0} w={438} h={714}/>
 {rules.map((z,i)=>{const q=e(f,[76,99,112][i],12);return <div key={z} style={{position:"absolute",left:420+56*(1-q),top:140+i*145,opacity:q,width:196,padding:"9px 14px",background:["#8e1934","#b8a46e","#dac39a"][i],boxShadow:"5px 10px 13px #0005",fontFamily:FONT.song,fontSize:56,fontWeight:900,color:i===0?WHITE:I}}>{z}</div>})}
 </div></div>
 <div style={{position:"absolute",inset:0,opacity:shift}}>
 <T text="每一轮" x={80} y={86} size={144} color="#b71937" sx={.79}/><T text="都重新递一遍" x={462} y={144} size={87} sx={.83} color={WHITE}/>
 <EnBack text="the same instructions, sent again every round" x={87} y={267} size={33} color="#c1a981"/>
 {rounds.map((t,i)=>{const q=e(f,t,10),x=100+i*365,arrive=p(f,t+21,8);return <div key={i} style={{position:"absolute",inset:0,opacity:q,transform:`translateX(${(1-q)*-90}px)`}}>
 <T text={"第"+(i+1)+"轮"} x={x+122} y={360} size={49} color={WHITE} align="c"/>
 <Doc x={x} y={431} w={239} h={358} tag/>
 <div style={{position:"absolute",left:x,top:431,width:239,height:358,border:"3px solid #d4b064",boxSizing:"border-box",opacity:p(f,t+2,6)*(1-p(f,t+13,8))}}/>
 <div style={{position:"absolute",left:x+93,top:803,fontFamily:FONT.sans,fontSize:24,color:"#d6c394",opacity:arrive}}>已递送</div>
 </div>})}
 <svg width="1920" height="1080" style={{position:"absolute"}}>{rounds.map((t,i)=>{const x=220+i*365,q=p(f,t+8,16);return <path key={i} d={`M${x} 788 V864 H1400 Q1460 864 1460 804 V${targetY+43} Q1460 ${targetY} ${targetX} ${targetY}`} stroke="#b7aa85" strokeWidth="2.5" fill="none" pathLength="1" strokeDasharray={`${q} 1`} opacity={.8*p(f,t+7,7)}/>})}</svg>
 {rounds.map((t,i)=>{const q=p(f,t+9,22),x=220+i*365,first=Math.min(1,q*4),mid=Math.max(0,Math.min(1,(q-.25)/.52)),last=Math.max(0,(q-.77)/.23),px=x+(1400-x)*mid+(targetX-1400)*last,py=788+76*first-(864-targetY)*last;return <div key={i} style={{position:"absolute",left:px-30,top:py-36,width:60,height:72,background:"#ebe1c6",borderLeft:"5px solid #8e1934",boxShadow:"0 0 12px #d1b26488",opacity:p(f,t+9,5)*(1-p(f,t+29,6)),transform:`rotate(${-5*(1-q)}deg)`}}><div style={{margin:"9px 6px",height:46,background:"repeating-linear-gradient(180deg,#8b826d 0px,#8b826d 1px,transparent 1px,transparent 6px)"}}/></div>})}
 {prop("car-engine",1482,399,410,428,{filter:`drop-shadow(0 22px 20px #0006) drop-shadow(0 0 ${Math.max(...recv)*17}px #c6a65c66)`})}
 <T text="模型" x={1690} y={323} size={81} color={WHITE} align="c"/>
 </div>
 <div style={{position:"absolute",bottom:110,left:88,color:"#ada99c",fontFamily:FONT.sans,fontSize:24}}>文档递送机制示意 · 行数为原片口径</div>
 </AbsoluteFill>;
};
'''+s[b:]
(t/"KeyReelR13.tsx").write_text(s)
s=(t/"CarStageR09.tsx").read_text().replace("CarStageR09","CarStageR13")
s=s.replace('q*1.23','q*1.48').replace('q*.31','q*.51').replace('q*.09','q*.17').replace('w*.46','w*.63')
s=s.replace('2.95*e,.39+.69*e,2.08-2.96*e','3.33*e,.39+.81*e,2.08-3.15*e').replace('.46+.29*e','.46+.42*e')
s=s.replace('s.engine.rotation.y=-.22-.23*e;','s.engine.rotation.y=-.22+.55*e; s.engine.visible=e>.015;')
s=s.replace('6.25+2.65*q','6.25+3.0*q').replace('s.camera.lookAt(.48*e,.58+.66*q,-.15*e)','s.camera.lookAt(.55*e,.58+.79*q,-.17*e)')
s=s.replace('new THREE.ShadowMaterial({opacity:.15})','new THREE.ShadowMaterial({opacity:.09})')
s=s.replace('key.shadow.radius=4','key.shadow.radius=6')
(t/"CarStageR13.tsx").write_text(s)
(t/"key-r13-entry.tsx").write_text((t/"key-r11-entry.tsx").read_text().replace("R11","R13"))

