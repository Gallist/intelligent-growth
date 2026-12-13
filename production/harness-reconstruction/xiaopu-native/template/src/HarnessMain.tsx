import React from "react";
import {AbsoluteFill, Img, Sequence, staticFile, useCurrentFrame} from "remotion";
import {Paper, SafeArea, clamp01, outCubic} from "./demo/common";
import {COL, FONT, T, EnBack} from "./kit/typekit";
import {G} from "./kit/motion";
import {TitleFX} from "./kit/titlefx";
import {LensFx2} from "./kit/lens2";
import {IsoStack} from "./kit/layers";
import {SubsA} from "./kit/akit";
import {ArticleZoom} from "./library/article-zoom/ArticleZoom";
import {TerminalWindow} from "./library/terminal-window/TerminalWindow";
import {PipelineFlow} from "./library/pipeline-flow/PipelineFlow";
import {ChapterTitle3D} from "./library/chapter-title-3d/ChapterTitle3D";
import {KineticTextStack} from "./library/kinetic-text-stack/KineticTextStack";
import {ChapterTag} from "./library/chapter-tag/ChapterTag";
import {shots, cues, evidence} from "./harness-data";
type Shot=(typeof shots)[number];
const P=(f:number,t:number,d:number=20)=>outCubic((f-t)/d);
const prop=(name:string,x:number,y:number,w:number,style:React.CSSProperties={})=><Img src={staticFile("library/props/"+name+".webp")} style={{position:"absolute",left:x,top:y,width:w,height:w,objectFit:"contain",filter:"drop-shadow(15px 26px 22px #0004)",...style}}/>;
const Label:React.FC<{text:string;x:number;y:number;size?:number;color?:string}>=({text,x,y,size=42,color=COL.ink})=><T text={text} x={x} y={y} size={size} color={color} shadow="soft" font={FONT.song}/>;
const Head:React.FC<{s:Shot;f:number;dark?:boolean}>=({s,f,dark})=><G f={f} t={0} enter="info" drift={false}><TitleFX text={s.title} x={100} y={90} size={Math.min(120,1550/(Math.max(5,s.title.length)*.77))} sx={.86} preset={dark?"cream":"ink"} depth={3} glow={0}/></G>;
const Orbit:React.FC<{s:Shot;f:number}>=({s,f})=>{
 const parts=s.detail.split("|"),t=s.to-s.from,mode=s.kind,outer=["outer","shrink","nested"].includes(mode),q=P(f,Math.round(t*.2),Math.max(20,Math.round(t*.38))), cx=1110,cy=520;
 const radius=mode==="shrink"?330-100*q:330;
 const active=parts.indexOf(s.title), labels=outer?["约束","告知","验证","纠正"]:parts;
 const modelX=mode==="loop-remove"?cx+520*q:cx,modelY=mode==="loop-remove"?cy-190*q:cy;
 return <><Head s={s} f={f}/><EnBack text={outer?"Harness":"Execution loop"} x={100} y={280} size={75} color={COL.enRed}/>
 <svg width="1920" height="920" style={{position:"absolute"}}>
 {outer&&<g opacity={P(f,7,25)}>{labels.map((l,i)=>{const a=-Math.PI/2+i*Math.PI/2,b=a+Math.PI/2;const x=(r:number,a:number)=>cx+r*Math.cos(a);const y=(r:number,a:number)=>cy+.70*r*Math.sin(a);return <path key={l} d={`M${x(radius,a)} ${y(radius,a)} A${radius} ${radius*.7} 0 0 1 ${x(radius,b)} ${y(radius,b)} L${x(169,b)} ${y(169,b)} A169 ${169*.7} 0 0 0 ${x(169,a)} ${y(169,a)} Z`} fill={active===i?"#c4aa6d":"#d9d0bb"} stroke="#746c5e" strokeWidth="2" opacity={P(f,10+i*12,18)}/>})}</g>}
 <ellipse cx={cx} cy={cy} rx={outer?165:radius} ry={(outer?165:radius)*.70} fill="none" stroke={COL.ink} strokeWidth="3" strokeDasharray={outer?"6 6":undefined} opacity={P(f,5,24)}/>
 {Array.from({length:3},(_,i)=>{let a=f*.012+i*2*Math.PI/3,r=outer?165:radius;return <circle key={i} cx={cx+r*Math.cos(a)} cy={cy+r*.70*Math.sin(a)} r="7" fill={COL.red2} opacity={P(f,20,18)}/>})}
 </svg>
 {prop("car-engine",modelX-135,modelY-135,270,{transform:`scale(${.88+.12*P(f,0,22)})`})}
 {labels.map((l,i)=>{const a=(outer?-45:-90)*Math.PI/180+i*2*Math.PI/labels.length,rr=outer?radius+56:radius;return <G key={i} f={f} t={Math.round(i*t/(labels.length+2))} enter="info" drift={false}><div style={{position:"absolute",left:cx+rr*Math.cos(a),top:cy+.70*rr*Math.sin(a),transform:"translate(-50%,-50%)",fontFamily:FONT.song,fontSize:58,fontWeight:900,color:active===i?COL.red2:COL.ink,background:outer?"transparent":"#eee9dd",padding:"4px 16px",boxShadow:outer?"none":"0 12px 25px #0003"}}>{l}</div></G>})}
 <G f={f} t={Math.min(45,Math.floor(t*.4))} enter="wipe" drift={false}><T text={mode==="loop-remove"?"模型 + 外部系统":outer?"执行 × 治理":"思考 → 行动 → 反馈"} x={100} y={415} size={49} sx={.9} color={COL.red2}/></G></>;
};
const Visual:React.FC<{s:Shot}>=({s})=>{
 const f=useCurrentFrame(),n=s.to-s.from,q=clamp01(f/n),dark=s.tone==="dark",parts=s.detail.split("|"),ink=dark?COL.cream:COL.ink;
 if(s.kind==="live")return <AbsoluteFill style={{background:"#151413"}}/>;
 if(s.kind==="source" && evidence[s.asset as keyof typeof evidence]){
  const e=evidence[s.asset as keyof typeof evidence];
  return <><ArticleZoom src={"evidence/"+s.asset+".png"} imgW={e.w} imgH={e.h} focus={e.focus} whiteFlashIn={false} panPx={40} durationFrames={n}/><ChapterTag title={s.detail} subtitle={s.title} color="#fff" barColor={COL.red2} titleSize={44} subtitleSize={27}/></>;
 }
 if(s.kind==="chapter")return <ChapterTitle3D items={[s.title,s.detail]} sfx={false} ghosts={["CHAPTER","HARNESS"]} accent={COL.red2}/>;
 if(s.kind==="flow")return <AbsoluteFill style={{background:"#161715"}}><PipelineFlow nodes={parts} highlight={parts.length-1} nodeWidth={310} gap={58}/></AbsoluteFill>;
 if(s.kind==="headline" && parts.length>1)return <KineticTextStack lines={parts.map((text,i)=>({text,atFrame:Math.round(n*i/(parts.length+1))}))} sfxImpact={false} fontSize={86} accent={COL.red2}/>;
 const Body=()=>{
 if(s.kind==="cloud"){
  return <><G f={f} t={0} enter="slam" drift={.4}><TitleFX text="Harness" x={800} y={340} size={210} preset="white" font={FONT.didone} sx={.93} depth={4} glow={.4} rot={-4}/></G>{parts.map((a,i)=>{const pos=[[110,95],[560,200],[90,395],[610,560],[1390,530],[1480,85],[1440,770],[260,720],[820,795]][i];return <G key={i} f={f} t={Math.round(i*n/11)} enter="info" drift={false}><div style={{position:"absolute",left:pos[0],top:pos[1],width:Math.min(550,a.length*55+95),height:112,transform:`rotate(${i%2?3:-3}deg)`,background:"linear-gradient(#33322c,#171715)",boxShadow:"0 18px 35px #0009"}}/><TitleFX text={a} x={pos[0]+25} y={pos[1]+13} size={a.length>7?53:80} font={/^[a-z]/i.test(a)?FONT.didone:FONT.song} sx={.82} preset="cream" depth={3} glow={0}/></G>})}</>;
 }
 if(s.kind==="car"){
  const e=P(f,25,Math.max(26,n*.38));return <><T text="Agent" x={80} y={285} size={510} color="#9b958b" o={.18} font={FONT.didone} shadow="none"/><G f={f} t={0} enter="info" drift={false}><TitleFX text="Agent = 模型 + Harness" x={220} y={85} size={116} sx={.8} font={FONT.latin} preset="ink" depth={3} glow={0}/></G>{prop("ev-hatchback",235-95*e,150-38*e,1010,{transform:`rotate(${-5*e}deg)`})}{prop("car-engine",1000+220*e,375,560,{opacity:e,transform:`scale(${.7+.3*e})`})}<G f={f} t={38} enter="info" drift={false}><TitleFX text="Harness" x={130} y={735} size={104} preset="red" sx={.83} font={FONT.didone} glow={0} depth={3}/><Label text="发动机 = 模型" x={1240} y={780} size={48}/></G></>;
 }
 if(["loop","loop-remove","outer","nested","shrink"].includes(s.kind))return <Orbit s={s} f={f}/>;
 if(s.kind==="prop"){
  return <><Head s={s} f={f} dark={dark}/><G f={f} t={8} enter="slam" origin="50% 80%" drift={false}>{s.asset==="steering"?<div style={{position:"absolute",left:960,top:230,width:600,height:600,borderRadius:"50%",border:"30px solid #555"}}/>:prop(s.asset,830,100,950,{transform:`translateX(${20*Math.sin(q*Math.PI)}px)`})}</G>{parts.slice(0,3).map((a,i)=><G key={i} f={f} t={Math.round(n*(.18+i*.2))} enter="wipe" drift={false}><Label text={a} x={110} y={330+i*125} size={Math.min(64,650/(a.length*.88))} color={ink}/></G>)}{s.asset==="sandbox-dome"&&prop("keyboard",1480,735,460,{filter:"blur(1px) drop-shadow(0 12px 16px #0004)",transform:"rotate(-15deg)"})}</>;
 }
 if(s.kind==="terminal"){
  return <><Head s={s} f={f} dark={dark}/><G f={f} t={0} enter="info" drift={false}><div style={{position:"absolute",left:440,top:235}}><TerminalWindow width={1300} title="机制示意 · NOT LIVE" enterAt={0}><div style={{fontFamily:FONT.mono,color:"#dfecd9",fontSize:44,minHeight:420}}>{parts.map((a,i)=><div key={i} style={{opacity:P(f,Math.round(i*n/(parts.length+1)),16),padding:"26px 0"}}><span style={{color:"#c9ad71"}}>› </span>{a}</div>)}</div></TerminalWindow></div></G></>;
 }
 if(s.kind==="dual"||s.kind==="stairs"||s.kind==="nested"){
  return <><Head s={s} f={f} dark={dark}/><IsoStack x={1040} y={540} w={940} gap={185} spread={P(f,8,Math.max(25,n*.48))} rx={-14} ry={-30} radius={5} layers={parts.map(a=>({name:a,solid:true,back:"#e3ded3",node:<AbsoluteFill style={{display:"flex",alignItems:"center",justifyContent:"center",fontFamily:FONT.song,fontSize:140,color:COL.ink,fontWeight:900}}>{a}</AbsoluteFill>}))}/></>;
 }
 if(s.kind==="timeline"||s.kind==="compare"||s.kind==="progress")return <><Head s={s} f={f} dark={dark}/>{parts.map((a,i)=><G f={f} t={Math.round(i*n/(parts.length+1))} enter="info" drift={false} key={i}><T text={a} x={160+i*1550/parts.length} y={400+i*30} size={Math.min(92,1500/(Math.max(4,a.length)*parts.length*.8))} color={ink}/><div style={{position:"absolute",left:160+i*1550/parts.length,top:540+i*30,width:Math.min(340,1300/parts.length)*P(f,Math.round(i*n/(parts.length+1)),26),height:5,background:COL.red2}}/></G>)}</>;
 return <><Head s={s} f={f} dark={dark}/><G f={f} t={Math.min(18,n*.2)} enter="wipe" drift={false}><T text={s.detail||"Harness"} x={130} y={415} size={Math.min(105,1600/(Math.max(6,(s.detail||"Harness").length)*.85))} color={ink} sx={.9}/></G></>;
 };
 return <LensFx2 ca={1.4} vig={.15} grain={.018} edgeBlur={0} bloom={0} pull={0}><Paper dark={dark}><SafeArea><Body/></SafeArea></Paper></LensFx2>
};
export const HarnessMain:React.FC=()=>{
 const f=useCurrentFrame();const s=shots.find(x=>f>=x.from&&f<x.to);
 return <AbsoluteFill style={{background:"#161616"}}>{s&&<Sequence from={s.from} durationInFrames={s.to-s.from} name={s.id+" "+s.title}><Visual s={s}/></Sequence>}{s?.kind!=="live"&&<SubsA cues={cues} fontSize={39} bottom={49}/>}</AbsoluteFill>
};

