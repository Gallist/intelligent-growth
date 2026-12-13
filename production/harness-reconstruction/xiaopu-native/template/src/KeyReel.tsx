import React from "react";
import {AbsoluteFill,Img,Sequence,staticFile,useCurrentFrame} from "remotion";
import {TitleFX} from "./kit/titlefx";
import {G} from "./kit/motion";
import {FONT} from "./kit/typekit";
import {ArticleZoom} from "./library/article-zoom/ArticleZoom";
import {PipelineFlow} from "./library/pipeline-flow/PipelineFlow";
import {TerminalWindow} from "./library/terminal-window/TerminalWindow";
import {cues} from "./harness-data";
export const clips=[
 {name:"空间拆解",a:922,b:1036},
 {name:"概念环演化",a:1036,b:1320},
 {name:"外层治理",a:3737,b:3910},
 {name:"原文聚焦",a:1320,b:1466},
 {name:"动态排版",a:593,b:782},
 {name:"数据表达",a:8605,b:8819},
 {name:"流程动画",a:7168,b:7391}
];
export const duration=clips.reduce((a,c)=>a+c.b-c.a,0);
const I="#282721",R="#8c1733",W="#f3ecdd";
const clamp=(v:number)=>Math.max(0,Math.min(1,v)),ease=(v:number)=>1-(1-clamp(v))**3;
const p=(f:number,t:number,d=18)=>ease((f-t)/d);
const label=(text:string,x:number,y:number,size=48,color=I,style:React.CSSProperties={})=><div style={{position:"absolute",left:x,top:y,color,fontSize:size,fontFamily:FONT.song,fontWeight:900,lineHeight:1.15,...style}}>{text}</div>;
const img=(name:string,x:number,y:number,w:number,h:number,style:React.CSSProperties={})=><Img src={staticFile("library/props/"+name+".webp")} style={{position:"absolute",left:x,top:y,width:w,height:h,objectFit:"contain",...style}}/>;
const Back:React.FC<{dark?:boolean}>=({dark})=><AbsoluteFill style={{background:dark?"radial-gradient(ellipse at 56% 42%,#36342d,#131412 85%)":"radial-gradient(ellipse at 45% 28%,#fbf8f0,#d5cfc3 90%)",overflow:"hidden"}}><Img src={staticFile("library/textures/concrete030.jpg")} style={{width:"100%",height:"100%",objectFit:"cover",opacity:dark?.10:.16,mixBlendMode:"multiply"}}/></AbsoluteFill>;
const Head:React.FC<{text:string;f:number;dark?:boolean;size?:number}>=({text,f,dark,size=100})=><G f={f} t={0} enter="info" drift={false}><TitleFX text={text} x={100} y={86} size={size} preset={dark?"cream":"ink"} sx={.86} depth={3} glow={0}/></G>;
const Car:React.FC=()=>{const f=useCurrentFrame(),q=p(f,24,55),e=p(f,53,34);
const x=460-85*q,y=320-135*q,w=1120,h=630;
return <AbsoluteFill><Back/><Head text="Agent = 模型 + Harness" f={f} size={110}/>
<svg width="1920" height="1080" style={{position:"absolute"}}>
<ellipse cx={925} cy={849} rx={550} ry={65} fill="#242721" opacity=".16"/>
<g opacity={q} transform={`translate(0 ${100*(1-q)})`}>
<path d="M460 727 L735 578 L1310 677 L1510 807 L1230 907 L630 865 Z" fill="#333c3a" stroke="#212623" strokeWidth="5"/>
<path d="M485 729 L740 600 L1300 694 L1460 802 L1230 875 L643 838 Z" fill="#747b72" stroke="#c3c4b5" strokeWidth="3"/>
{[0,1,2,3,4,5,6].map(i=><path key={i} d={`M${550+i*113} ${760+i*6} l145 -120`} stroke="#d5d2c5" strokeWidth="4" opacity=".6"/>)}
{[[650,820],[1335,844],[790,650],[1445,740]].map(([a,b],i)=><g key={i} transform={`translate(${a} ${b}) rotate(-18)`}><ellipse rx="58" ry="85" fill="#222827" stroke="#141918" strokeWidth="5"/><ellipse rx="36" ry="59" fill="#93998f" stroke="#d5d5cc" strokeWidth="4"/><ellipse rx="12" ry="22" fill="#303530"/></g>)}
</g>
<g opacity={e}><path d="M1210 665 L1490 460" stroke={R} strokeWidth="4" strokeDasharray="9 8"/><path d="M570 725 H215 V793" fill="none" stroke={I} strokeWidth="2"/></g></svg>
{img("ev-hatchback",x,y,w,h,{clipPath:q>.01?"polygon(0 0,100% 0,100% 76%,94% 86%,59% 79%,47% 64%,37% 72%,13% 68%,0 77%)":undefined,transform:`rotate(${-4*q}deg)`,filter:"drop-shadow(0 25px 21px #0004)"})}
{img("car-engine",970+320*e,430-180*e,340+140*e,340+140*e,{opacity:p(f,32,20),filter:"drop-shadow(0 22px 21px #0005)",transform:`rotate(${-7+7*e}deg)`})}
<div style={{opacity:e}}>{label("模型",1390,686,76,R)}{label("Harness",150,820,80,I)}{label("结构示意 · 非真实车辆拆解",140,925,30,"#665f52",{fontWeight:500})}</div>
</AbsoluteFill>};
const Ring:React.FC<{outer?:boolean}>=({outer=false})=>{const f=useCurrentFrame(),q=p(f,24,75),remove=outer?0:p(f,150,75),r=outer?322:310,cx=990,cy=535,ry=r*.68;const names=outer?["约束","告知","验证","纠正"]:["大脑","指令","工具","记忆"];const a=(i:number)=>-Math.PI/2+i*Math.PI/2;
const pos=(radius:number,theta:number)=>[cx+radius*Math.cos(theta),cy+radius*.68*Math.sin(theta)];
return <AbsoluteFill><Back/><Head text={outer?"在执行层之外，再包一层":"把 Agent 拆开看"} f={f} size={100}/><svg width="1920" height="1080" style={{position:"absolute"}}>
<ellipse cx={cx} cy={cy+24} rx={r} ry={ry} fill="#443e31" opacity=".15"/>
{outer&&names.map((n,i)=>{let aa=a(i),bb=a(i+1),A=pos(r,aa),B=pos(r,bb),C=pos(175,bb),D=pos(175,aa);return <g key={n} opacity={p(f,38+i*19,18)}><path d={`M${A.join(" ")} A${r} ${ry} 0 0 1 ${B.join(" ")} L${C.join(" ")} A175 119 0 0 0 ${D.join(" ")} Z`} fill={["#ceb87f","#e0d4b1","#b9b19a","#d6b2b1"][i]} stroke="#635a48" strokeWidth="3"/></g>})}
<ellipse cx={cx} cy={cy} rx={outer?175:r} ry={outer?119:ry} fill="none" stroke={outer?R:I} strokeWidth="4" pathLength={1} strokeDasharray={`${q} 1`}/>
{[0,1,2].map(i=>{let rr=outer?175:r,ang=f*.024+i*2.094;return <circle key={i} cx={cx+rr*Math.cos(ang)} cy={cy+rr*.68*Math.sin(ang)} r={10} fill={R} opacity={q}/>})}
{!outer&&<path d={`M990 535 Q1320 300 ${990+620*remove} ${535-180*remove}`} stroke={R} strokeWidth="3" strokeDasharray="12 9" fill="none" opacity={remove}/>}
</svg>
{img("car-engine",cx-148+620*remove,cy-148-180*remove,296,296,{filter:"drop-shadow(0 24px 16px #0005)",transform:`scale(${.8+.2*q})`})}
{names.map((n,i)=>{const theta=outer?a(i)+Math.PI/4:a(i),rr=outer?r+85:r+55,[x,y]=pos(rr,theta);return <div key={n} style={{position:"absolute",left:x,top:y,transform:"translate(-50%,-50%)",fontSize:58,fontFamily:FONT.song,fontWeight:900,color:outer?I:R,opacity:p(f,12+i*17,22)*(i===0&&!outer?1-remove:1),background:outer?"transparent":"#f0ebdf",padding:"6px 20px",boxShadow:outer?"none":"0 12px 24px #0002"}}>{n}</div>})}
{label(outer?"执行":"循环",100,330,83,I)}{label(outer?"治理":"Harness",100,455,91,R)}
{outer?label("循环 + 工具",758,750,50,I):<div style={{opacity:remove}}>{label("模型",1470,525,62,R)}{label("剩下的是 Harness",100,825,65,R)}</div>}
</AbsoluteFill>};
const Evidence:React.FC=()=>{const f=useCurrentFrame();return <AbsoluteFill>
{f<63?<ArticleZoom src="evidence/langchain.png" imgW={1620} imgH={1300} focus={{x:420,y:250,w:810,h:250}} durationFrames={63} panPx={28} whiteFlashIn={false}/>:<ArticleZoom src="evidence/langchain.png" imgW={1620} imgH={1300} focus={{x:385,y:1005,w:865,h:220}} highlight={{x:407,y:1138,w:404,h:29}} durationFrames={146} panPx={26} whiteFlashIn={false} accent={R}/>}
<div style={{position:"absolute",left:95,top:65,background:"#262521",padding:"18px 28px",color:"#f4edda",fontFamily:FONT.song,fontSize:35,fontWeight:800}}>LANGCHAIN · 2026.03.10</div></AbsoluteFill>};
const Cloud:React.FC=()=>{const f=useCurrentFrame();const items=[["循环",130,100,0],["工具",550,210,16],["权限",100,385,34],["沙箱",580,560,51],["AGENTS.md",1325,492,75],["Skill",1460,90,92],["压缩",1510,760,116],["子 Agent",245,750,138],["验收",900,815,160]] as const;
return <AbsoluteFill><Back dark/><G f={f} t={0} enter="slam" drift={false}><TitleFX text="Harness" x={775} y={315} size={210} preset="white" font={FONT.didone} sx={.92} depth={4} glow={.2} rot={-4}/></G>{items.map(([n,x,y,t],i)=><G f={f} t={t} enter="info" drift={false} key={n}><div style={{position:"absolute",left:x,top:y,width:Math.min(530,n.length*54+85),height:105,background:"linear-gradient(#3b3830,#181916)",boxShadow:"0 17px 35px #0009",transform:`rotate(${i%2?2:-3}deg)`}}/><TitleFX text={n} x={x+18} y={y+10} size={n.length>7?48:72} font={/^[a-z]/i.test(n)?FONT.didone:FONT.song} preset="cream" sx={.8} depth={2} glow={0}/></G>)}</AbsoluteFill>};
const Data:React.FC=()=>{const f=useCurrentFrame(),q=p(f,87,75);
return <AbsoluteFill><ArticleZoom src="evidence/metr.png" imgW={1620} imgH={1300} focus={{x:235,y:650,w:1140,h:530}} durationFrames={214} panPx={22} whiteFlashIn={false}/>
<div style={{position:"absolute",left:120,top:53,color:"#fff",background:"#252823",padding:"16px 24px",fontSize:33,fontFamily:FONT.song}}>METR · 50% 成功率 · 人类专家耗时</div>
<div style={{position:"absolute",right:105,top:155,background:"#1d211ee9",border:"1px solid #6d776b",padding:"28px 35px",color:W,width:490,boxShadow:"0 20px 45px #0006"}}>
<div style={{fontFamily:FONT.song,fontSize:36}}>任务完成时间跨度</div>
<div style={{fontFamily:FONT.didone,fontSize:108,color:"#d8c293",fontWeight:700}}>{q<.01?"4 min":q<.96?Math.round(4+(960-4)*q)+" min":"≈ 16 h"}</div>
<div style={{fontFamily:FONT.song,fontSize:28}}>原图近似读数；16小时以上不可靠</div>
</div></AbsoluteFill>};
const Flow:React.FC=()=>{const f=useCurrentFrame();return <AbsoluteFill><Back dark/><Head text="每一轮，重新递给模型" f={f} dark size={106}/><div style={{position:"absolute",left:100,top:245}}><TerminalWindow width={1720} title="AGENTS.md · 机制示意" enterAt={0}><div style={{fontFamily:FONT.mono,fontSize:44,color:"#e7e7d9"}}>{["规矩","窍门","检查要求"].map((n,i)=><div key={n} style={{opacity:p(f,10+i*25,18),padding:"10px 0"}}><span style={{color:"#d3ac61"}}>› </span>{n}</div>)}</div></TerminalWindow></div><div style={{position:"absolute",left:0,top:280,width:"100%",height:"100%",opacity:p(f,82,20)}}><PipelineFlow nodes={["规矩","窍门","检查","模型"]} nodeWidth={300} gap={65} highlight={3} caption="每轮执行都带着同一套要求"/></div></AbsoluteFill>};
const Visual:React.FC<{idx:number}>=({idx})=>idx===0?<Car/>:idx===1?<Ring/>:idx===2?<Ring outer/>:idx===3?<Evidence/>:idx===4?<Cloud/>:idx===5?<Data/>:<Flow/>;
const Sub:React.FC<{idx:number}>=({idx})=>{const f=useCurrentFrame(),c=clips[idx],af=c.a+f;const cue=cues.find(x=>af>=x.from&&af<x.to);return <><div style={{position:"absolute",left:65,top:32,color:"#f3eee2",background:"#272821d9",padding:"8px 18px",fontSize:24,fontFamily:FONT.sans,zIndex:10}}>关键能力 · {c.name}</div>{cue&&<div style={{position:"absolute",bottom:35,left:0,right:0,textAlign:"center",zIndex:20}}><span style={{background:"#181a19db",color:"#fff",padding:"6px 18px",fontFamily:FONT.sans,fontWeight:600,fontSize:36}}>{cue.text.replace(/agents/gi,"Agent")}</span></div>}</>};
export const KeyReel:React.FC=()=>{let at=0;return <AbsoluteFill>{clips.map((c,i)=>{const start=at;at+=c.b-c.a;return <Sequence key={i} from={start} durationInFrames={c.b-c.a} name={c.name}><Visual idx={i}/><Sub idx={i}/></Sequence>})}</AbsoluteFill>};

