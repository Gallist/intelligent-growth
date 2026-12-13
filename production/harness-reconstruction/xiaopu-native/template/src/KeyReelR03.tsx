import React from "react";
import {AbsoluteFill,Img,Sequence,staticFile,useCurrentFrame} from "remotion";
import {FONT,T,EnBack} from "./kit/typekit";
import {G,easeIO,ease3o} from "./kit/motion";
import {TitleFX} from "./kit/titlefx";
import {ArticleZoom} from "./library/article-zoom/ArticleZoom";
import {cues} from "./harness-data";
export const clips=[{name:"空间拆解",a:922,b:1036},{name:"概念环演化",a:1036,b:1320},{name:"外层治理",a:3737,b:3910},{name:"原文聚焦",a:1320,b:1466},{name:"动态排版",a:593,b:782},{name:"数据表达",a:8605,b:8819},{name:"流程动画",a:7168,b:7391}];
export const duration=clips.reduce((a,c)=>a+c.b-c.a,0);
const I="#22201d",RED="#910a25",WHITE="#f2eee3";
const c=(x:number)=>Math.max(0,Math.min(1,x));
const p=(f:number,a:number,d=18)=>easeIO(c((f-a)/d));
const e=(f:number,a:number,d=18)=>ease3o(c((f-a)/d));
const text=(s:string,x:number,y:number,z:number,color=I,style:React.CSSProperties={})=><div style={{position:"absolute",left:x,top:y,fontSize:z,lineHeight:1.13,fontFamily:FONT.song,fontWeight:900,color,whiteSpace:"nowrap",...style}}>{s}</div>;
const image=(src:string,x:number,y:number,w:number,h:number,style:React.CSSProperties={})=><Img src={staticFile(src)} style={{position:"absolute",left:x,top:y,width:w,height:h,objectFit:"contain",...style}}/>;
const prop=(src:string,x:number,y:number,w:number,h:number,style:React.CSSProperties={})=>image("library/props/"+src+".webp",x,y,w,h,style);
const Bg:React.FC<{dark?:boolean}>=({dark=false})=><AbsoluteFill style={{background:dark?"radial-gradient(ellipse at 65% 43%,#363026 0%,#151613 65%,#0e100e 100%)":"radial-gradient(ellipse at 45% 40%,#f8f6ef 0%,#e6e2d9 58%,#bab6ab 100%)",overflow:"hidden"}}><Img src={staticFile("library/textures/concrete030.jpg")} style={{width:"100%",height:"100%",objectFit:"cover",opacity:dark?.1:.25,mixBlendMode:"multiply"}}/></AbsoluteFill>;
const Card:React.FC<{title:string;sub:string;x:number;y:number;w?:number;h?:number;gold?:boolean;f:number;at?:number;rot?:number;opacity?:number}>=({title,sub,x,y,w=265,h=174,gold=false,f,at=0,rot=0,opacity=1})=>{const q=e(f,at,12);return <div style={{position:"absolute",left:x-w/2,top:y-h/2,width:w,height:h,background:gold?"linear-gradient(145deg,#eee1b5,#c9ab6c)":"linear-gradient(145deg,#fbf8f1,#e3ded1)",boxShadow:"9px 20px 25px #39312430,0 3px 7px #0002",transform:`translateY(${(1-q)*32}px) rotate(${rot}deg) scale(${.94+.06*q})`,opacity:opacity*q,display:"flex",alignItems:"center",justifyContent:"center",flexDirection:"column",fontFamily:FONT.song,color:I}}><div style={{fontSize:w<200?(title.length>2?41:50):(title.length>3?48:81),fontWeight:900,letterSpacing:w<200?-1:-3,whiteSpace:"nowrap",lineHeight:1.05,transform:"scaleX(.86)"}}>{title}</div><div style={{fontFamily:FONT.didone,fontStyle:"italic",fontSize:w<200?17:22,whiteSpace:"nowrap",color:"#75684d"}}>{sub}</div></div>};
const Caption:React.FC<{idx:number}>=({idx})=>{const f=useCurrentFrame(),a=clips[idx].a+f;let t=cues.find(x=>a>=x.from&&a<x.to)?.text||"";t=t.replace(/agents/gi,"Agent").replace(/Agent.md/gi,"AGENTS.md").replace(/Agent等于/,"Agent 等于").replace(/那270多行/,"那 270 多行");return t?<div style={{position:"absolute",bottom:35,left:0,right:0,textAlign:"center",zIndex:90}}><span style={{display:"inline-block",maxWidth:1730,fontFamily:FONT.sans,fontSize:40,color:"#fff",background:"#20201dcc",padding:"7px 17px",borderRadius:3,lineHeight:1.25}}>{t}</span></div>:null};
const Car:React.FC=()=>{const f=useCurrentFrame(),q=p(f,49,31),d=p(f,65,25),h=p(f,70,20);const x=490-75*q,y=355-188*q,w=1050,hh=w*642/1180;return <AbsoluteFill><Bg/>
<T text="Agent" x={960} y={275} size={510} font={FONT.didone} align="c" color="#a9a69d" o={.28} shadow="none"/>
<svg width="1920" height="1080" style={{position:"absolute"}}><ellipse cx="958" cy={830} rx={540} ry={50} fill="#5c594f" opacity=".14"/>
<g opacity={q} transform={`translate(0 ${(1-q)*-85})`}>
<path d="M510 691 L775 570 L1335 650 L1450 739 L1220 856 L635 806 Z" fill="#242624" stroke="#171916" strokeWidth="5"/>
<path d="M512 682 L775 566 L1335 646 L1440 732 L1220 825 L635 780 Z" fill="#62635c" stroke="#343733" strokeWidth="4"/>
<path d="M630 740L835 640L1220 690L1340 747L1190 799Z" fill="#3c3f39" stroke="#9a9d90" strokeWidth="3"/>
{[0,1,2,3,4].map(i=><path key={i} d={`M${650+i*111} ${759+i*8}l170 -84`} stroke="#a5a59a" strokeWidth="4" opacity=".5"/>)}
<path d="M640 787L1190 842L1190 867L640 812Z" fill="#20211e"/>
<path d="M1190 842L1410 740L1410 765L1190 867Z" fill="#353632"/>
</g>
<g opacity={h}><path d="M468 560 H322 V785 H465" fill="none" stroke={RED} strokeWidth="3"/><path d="M1522 565 L1680 465 H1810" fill="none" stroke={I} strokeWidth="2"/></g>
</svg>
{image("key-r03/car-shell.png",x,y,w,hh,{opacity:q,filter:"drop-shadow(0 19px 12px #332e2939)"})}
{prop("ev-hatchback",490,355,1050,571,{opacity:1-q})}
{image("key-r02/wheel-rear.png",487-115*q,647+67*q,126,230,{opacity:q,transform:`rotate(${-10*q}deg)`,filter:"drop-shadow(0 15px 8px #0003)"})}
{image("key-r02/wheel-front.png",862-28*q,671+125*q,196,258,{opacity:q,transform:`rotate(${-8*q}deg)`,filter:"drop-shadow(0 15px 8px #0003)"})}
{prop("car-engine",1120+240*d,480+65*d,466,425,{opacity:d,filter:"drop-shadow(0 22px 15px #0004)"})}
<G f={f} t={32} enter="info" d={9} drift={false}><T text="Agent =" x={615} y={70} size={103} font={FONT.didone} shadow="soft"/></G>
<G f={f} t={46} enter="pop" d={8} drift={false}><div style={{position:"absolute",left:1007,top:71,width:172,height:122,background:"#d3b77c",boxShadow:"5px 10px 12px #0002"}}/><T text="模型" x={1023} y={81} size={85} sx={.86}/></G>
<G f={f} t={69} enter="info" d={12} drift={false}><T text="+" x={1190} y={84} size={88} font={FONT.didone}/><T text="Harness" x={1271} y={73} size={100} color={RED} font={FONT.didone}/></G>
<div style={{opacity:h}}><T text="Harness" x={38} y={541} size={87} color={RED} font={FONT.didone}/><EnBack text="everything else" x={63} y={670} size={29}/><T text="发动机 = 模型" x={1475} y={367} size={48} sx={.86}/><EnBack text="the engine · the model" x={1479} y={430} size={27}/>{text("物件隐喻示意",78,933,27,"#6b665a",{fontWeight:500})}</div></AbsoluteFill>};
const Loop:React.FC=()=>{const f=useCurrentFrame();let intro=f<112, q=p(f,112,37),remove=p(f,152,62),red=p(f,219,30);const cx=960,cy=530,rx=480,ry=315;const colors=red>.5?RED:I;
const positions=[[960,236],[1430,487],[960,839],[489,487]];
return <AbsoluteFill><Bg/>
{intro?<><G f={f} t={0} enter="info" d={13} drift={false}><T text="Agent" x={80} y={60} size={91} font={FONT.didone}/><T text="的四个组成" x={385} y={74} size={72}/></G>
{[{t:"大脑",s:"model",x:465,y:341,a:20,im:"cpu-chip"},{t:"指令",s:"instructions",x:1435,y:341,a:42,im:"manual-spines"},{t:"工具",s:"tools",x:1435,y:762,a:68,im:"keyboard"},{t:"记忆",s:"memory",x:465,y:762,a:89,im:"book-stack-blank"}].map(z=><div key={z.t} style={{opacity:e(f,z.a,14),transform:`translateY(${(1-e(f,z.a,14))*24}px)`}}>{prop(z.im,z.x-220,z.y-145,310,270,{filter:"drop-shadow(5px 17px 13px #0003)"})}<Card title={z.t} sub={z.s} x={z.x+175} y={z.y} w={265} h={154} f={f} at={z.a} gold={z.t==="大脑"}/></div>)}</>:<>
<svg width="1920" height="1080" style={{position:"absolute"}}><ellipse cx={cx} cy={cy} rx={rx} ry={ry} fill="none" stroke={colors} strokeWidth="5" pathLength="1" strokeDasharray={`${q} 1`} transform="rotate(-3 960 530)"/>
{[.11,.38,.63,.87].map((v,i)=>{const a=v*Math.PI*2+(f-112)*.006,x=cx+rx*Math.cos(a),y=cy+ry*Math.sin(a),ang=Math.atan2(ry*Math.cos(a),-rx*Math.sin(a))*180/Math.PI;return <g key={i} transform={`translate(${x} ${y}) rotate(${ang})`} opacity={q}><path d="M-17 -12 L7 0 L-17 12" fill="none" stroke={colors} strokeWidth="5" strokeLinecap="round"/></g>})}</svg>
{["大脑","指令","工具","记忆"].map((t,i)=><Card key={t} title={t} sub={["model","instructions","tools","memory"][i]} x={positions[i][0]} y={positions[i][1]-(i===0?remove*270:0)} f={f} at={112+i*3} gold={i===0} opacity={i===0?1-p(f,187,40):1} rot={[-2,2,-1,-2][i]}/>)}
<div style={{opacity:p(f,150,17)*(1-red)}}><T text="大脑 = 模型" x={70} y={90} size={84} sx={.85}/><EnBack text="the brain · the model" x={78} y={202} size={30}/></div>
<div style={{opacity:red}}><T text="剩下的，全是" x={75} y={86} size={78} sx={.86}/><EnBack text="everything except the model" x={83} y={189} size={33}/><TitleFX text="Harness" x={745} y={449} size={145} font={FONT.didone} preset="red" depth={2} glow={0}/></div></>}
</AbsoluteFill>};
const Outer:React.FC=()=>{const f=useCurrentFrame(),q=p(f,0,40),grow=p(f,0,43),cx=1040,cy=600,rx=335,ry=226,orx=335+260*grow,ory=226+172*grow;const v=[["看图",0,-1],["上网",.79,-.68],["跑命令",1,.15],["改文件",0,1],["列计划",-1,.15]];
return <AbsoluteFill><Bg/><div style={{transform:`scale(${1.065-.065*grow})`,transformOrigin:"55% 55%",position:"absolute",inset:0}}>
<svg width="1920" height="1080" style={{position:"absolute"}}>
<ellipse cx={cx} cy={cy} rx={rx} ry={ry} fill="none" stroke="#37342c" strokeWidth="4"/>
<ellipse cx={cx} cy={cy} rx={orx} ry={ory} fill="none" stroke={I} strokeWidth="5" opacity={q}/>
{[0,1,2,3].map(i=>{const a=i*Math.PI/2;return <line key={i} x1={cx+rx*Math.cos(a)} y1={cy+ry*Math.sin(a)} x2={cx+orx*Math.cos(a)} y2={cy+ory*Math.sin(a)} stroke="#5e594c" strokeWidth="2" opacity={p(f,40+i*7,12)}/>})}
{[0,1,2].map(i=>{const a=f*.024+i*2.094,x=cx+rx*Math.cos(a),y=cy+ry*Math.sin(a);return <circle key={i} cx={x} cy={y} r="7" fill={RED}/>})}
</svg>
{prop("car-engine",cx-132,cy-155,264,246,{filter:"drop-shadow(0 20px 14px #0004)"})}
{v.map(([t,x,y],i)=><Card key={String(t)} title={String(t)} sub={["vision","web","shell","edit","plan"][i]} x={cx+Number(x)*rx} y={cy+Number(y)*ry} w={177} h={103} f={f} at={0} rot={i%2?-2:2}/>)}
{[{t:"约束",sub:"constraints",a:99,x:1520,y:296},{t:"告知",sub:"context",a:117,x:1532,y:829},{t:"验证",sub:"verification",a:135,x:534,y:829},{t:"纠正",sub:"correction",a:151,x:523,y:296}].map(z=><div key={z.t} style={{opacity:p(f,z.a,17),transform:`translateY(${(1-p(f,z.a,17))*22}px)`}}><T text={z.t} x={z.x} y={z.y} size={66} align="c" sx={.82} color={I}/><EnBack text={z.sub} x={z.x} y={z.y+78} size={24} align="c"/></div>)}
</div>
<T text="外面还得再包一层" x={63} y={74} size={71} sx={.79}/>
<G f={f} t={45} enter="info" d={12} drift={false}><T text="我习惯分成" x={66} y={188} size={62} sx={.8}/><T text="四样" x={394} y={172} size={100} sx={.8} color={RED}/></G>
</AbsoluteFill>};
const Evidence:React.FC=()=>{const f=useCurrentFrame();return <AbsoluteFill>{f<78?<><Bg/>{image("evidence/langchain.png",120-80*p(f,0,78),-200,1430,1148,{transform:`rotate(${-7+2*p(f,0,78)}deg) scale(${1.05+.07*p(f,0,78)})`,filter:"drop-shadow(12px 22px 19px #0004)"})}<G f={f} t={10} enter="info" d={14} drift={false}><TitleFX text="LangChain" x={825} y={470} size={177} font={FONT.didone} preset="ink" depth={3} glow={0} rot={-2}/><T text="做 Agent 框架的那家公司" x={1150} y={681} size={43} sx={.85}/></G></>:<><ArticleZoom src="key-r02/langchain-padded.png" imgW={1620} imgH={1720} focus={{x:400,y:1106,w:860,h:182}} highlight={{x:410,y:1138,w:383,h:30}} startFrame={78} durationFrames={68} panPx={36} accent="#f0b800" whiteFlashIn={false}/><G f={f} t={80} enter="info" d={13} drift={false}><div style={{position:"absolute",left:414,top:740,width:1100,height:147,background:"#eee9d7",boxShadow:"5px 14px 20px #0003"}}/><T text="不是模型的部分，都是" x={435} y={765} size={62} sx={.87}/><T text="Harness" x={1118} y={753} size={80} color={RED} font={FONT.didone}/></G></>}
</AbsoluteFill>};
const Cloud:React.FC=()=>{const f=useCurrentFrame();const items=[["循环",135,105,0,68],["工具",630,234,20,55],["权限",150,388,37,70],["沙箱",690,515,56,62],["AGENTS.md",1150,521,72,59],["Skill",1510,115,87,63],["压缩",1500,771,113,62],["子 Agent",420,770,140,54],["验收",1020,780,158,89]] as const;return <AbsoluteFill><Bg dark/>
{[0,1,2,3].map(i=><div key={i} style={{position:"absolute",left:-110+(f*1.2),top:90+i*218,width:2200,height:32,background:"linear-gradient(90deg,transparent,#77715a22,transparent)",filter:"blur(13px)"}}/>)}
<T text="Harness" x={1805} y={260} size={157} align="r" font={FONT.didone} italic color="#f2efdf" shadow="soft" o={e(f,0,14)}/>
{items.map(([n,x,y,at,z],i)=><G key={n} f={f} t={at} enter="pop" d={9} drift={false}><div style={{position:"absolute",left:x,top:y,width:n==="AGENTS.md"?390:n==="子 Agent"?310:190,height:105,background:"linear-gradient(#38352d,#1c1b17)",transform:`rotate(${i%2?2:-2}deg)`,boxShadow:"0 11px 22px #0009"}}/><div style={{position:"absolute",left:x-10,top:y-10,width:19,height:19,background:"#d3b467",transform:"rotate(45deg)",boxShadow:"0 0 13px #c9a357"}}/><TitleFX text={n} x={x+17} y={y+9} size={z} sx={.83} font={/^[a-z]/i.test(n)?FONT.didone:FONT.song} preset="cream" depth={2} glow={0}/></G>)}
</AbsoluteFill>};
const Data:React.FC=()=>{const f=useCurrentFrame(),big=f>=110,q=p(f,151,47),count=Math.min(240,Math.max(1,Math.floor(1+239*q)));return <AbsoluteFill><Bg dark={big}/>
{!big?<><T text="GPT-4 那时候" x={80} y={125} size={78} sx={.85}/>{image("key-r02/metr-chart.png",680,182,1125,690,{filter:"drop-shadow(7px 17px 16px #0003)",transform:`scale(${1+.02*p(f,0,109)})`})}<G f={f} t={65} enter="info" d={12} drift={false}><TitleFX text="4" x={112} y={306} size={322} preset="red" font={FONT.didone} glow={0} depth={3}/><T text="分钟" x={386} y={489} size={97} color={RED}/><T text="人类专家完成该任务的耗时" x={77} y={757} size={31} sx={.87}/></G></>:<>
<T text="到了今年新测的模型" x={100} y={82} size={60} color={WHITE} sx={.88} o={1-e(f,146,10)}/><T text="1 格 = 4 分钟" x={102} y={179} size={43} color="#caac68" sx={.9} o={1-e(f,146,10)}/>{image("key-r02/metr-chart.png",1405,62,425,251,{filter:"drop-shadow(0 14px 18px #0006)"})}
<div style={{position:"absolute",left:100,top:107,opacity:e(f,148,11)}}><div style={{fontFamily:FONT.song,color:WHITE,fontSize:55,fontWeight:800,display:"flex",alignItems:"baseline",gap:12}}>至少 <span style={{fontFamily:FONT.didone,color:"#d38936",fontSize:215,lineHeight:.92}}>16</span> 小时 <span style={{fontFamily:FONT.sans,fontSize:35,fontWeight:400,color:"#d2cebd"}}>≈ 240 个 4 分钟</span></div></div>
<div style={{position:"absolute",left:105,top:369,display:"grid",gridTemplateColumns:"repeat(24, 58px)",gap:6}}>{Array.from({length:240},(_,i)=><div key={i} style={{height:37,background:i<count?(i===0?"#d18a35":"#b7af80"):"#22231f",border:"1px solid #6b655230",boxShadow:i<count?"inset 0 1px #f8eed955":undefined}}/>)}</div><div style={{position:"absolute",left:110,top:887,color:"#bab5a5",fontFamily:FONT.sans,fontSize:28}}>按原片近似值示意 · METR 50% 成功率 · 16 小时以上测量不可靠</div>
</>}</AbsoluteFill>};
const Doc:React.FC<{x:number;y:number;w:number;h:number;tag?:boolean}>=({x,y,w,h,tag=false})=><div style={{position:"absolute",left:x,top:y,width:w,height:h,background:"#f2f1e9",border:"1px solid #d5d0c1",boxShadow:"3px 13px 19px #0005"}}><div style={{height:"100%",overflow:"hidden"}}><Img src={staticFile("key-r02/document.png")} style={{width:"100%",height:"100%",objectFit:"cover"}}/></div>{tag&&["规矩","窍门","检查"].map((s,i)=><div key={s} style={{position:"absolute",left:"100%",top:24+i*h*.19,background:["#7e1832","#c7b56a","#cdb68b"][i],color:i===0?"#fff":"#2d2921",fontSize:w*.13,fontWeight:900,fontFamily:FONT.song,padding:"3px 7px",whiteSpace:"nowrap"}}>{s}</div>)}</div>;
const Flow:React.FC=()=>{const f=useCurrentFrame(),shift=p(f,136,11),more=p(f,143,12);return <AbsoluteFill><Bg dark/>
<div style={{opacity:1-shift}}><T text="Codex 给模型的说明" x={100} y={263} size={75} color={WHITE} sx={.85}/><G f={f} t={32} enter="info" d={13} drift={false}><TitleFX text="270+" x={135} y={447} size={230} font={FONT.didone} preset="gold" glow={0} depth={3}/><T text="行" x={690} y={605} size={90} color={WHITE}/></G><Doc x={930} y={153} w={470} h={745} tag={f>82}/></div>
<div style={{opacity:shift}}><T text="每一轮" x={80} y={106} size={130} color="#ae1936" sx={.82}/><T text="都重新递一遍" x={455} y={150} size={74} sx={.85} color={WHITE}/><EnBack text="the instructions, sent again every round" x={92} y={269} size={31} color="#bfa37f"/><svg width="1920" height="1080" style={{position:"absolute"}}><path d="M126 829 H1470" stroke="#b6aa8d" strokeWidth="3" fill="none"/>{[0,1,2,3].map(i=><path key={i} d={`M${260+i*311} 723 V829`} stroke="#b6aa8d" strokeWidth="3" opacity={p(f,[138,147,157,179][i],11)}/>)}<path d="M1449 817 L1470 829 L1449 841" stroke="#b6aa8d" strokeWidth="3" fill="none"/><circle cx={126+1344*p(f,149,73)} cy="829" r="9" fill="#e0b64f" opacity={more}/></svg>
{[0,1,2,3].map(i=>{const q=p(f,[138,147,157,179][i],11);return <div key={i} style={{position:"absolute",inset:0,opacity:q,transform:`translateX(${-28*(1-q)}px)`}}><T text={"第"+(i+1)+"轮"} x={166+i*311} y={347} size={36} color={WHITE}/><Doc x={130+i*311} y={381} w={237} h={342} tag/></div>})}
{prop("car-engine",1480,442,380,365,{filter:"drop-shadow(0 22px 20px #0005)"})}<T text="模型" x={1600} y={334} size={67} color={WHITE}/></div>
<div style={{position:"absolute",bottom:109,left:92,color:"#ada99c",fontFamily:FONT.sans,fontSize:24}}>文档递送机制示意 · 行数为原片口径</div>
</AbsoluteFill>};
const Scene:React.FC<{idx:number}>=({idx})=>idx===0?<Car/>:idx===1?<Loop/>:idx===2?<Outer/>:idx===3?<Evidence/>:idx===4?<Cloud/>:idx===5?<Data/>:<Flow/>;
export const KeyReelR02:React.FC=()=>{let start=0;return <AbsoluteFill>{clips.map((v,idx)=>{const a=start;start+=v.b-v.a;return <Sequence key={idx} from={a} durationInFrames={v.b-v.a} name={v.name}><Scene idx={idx}/><Caption idx={idx}/></Sequence>})}</AbsoluteFill>};


export const patchIndices=[0,2,4,5,6];
export const patchDuration=patchIndices.reduce((sum,i)=>sum+clips[i].b-clips[i].a,0);
export const KeyReelPatch:React.FC=()=>{let start=0;return <AbsoluteFill>{patchIndices.map(idx=>{const v=clips[idx],a=start;start+=v.b-v.a;return <Sequence key={idx} from={a} durationInFrames={v.b-v.a} name={v.name}><Scene idx={idx}/><Caption idx={idx}/></Sequence>})}</AbsoluteFill>};
