import React, {CSSProperties, ReactNode} from "react";
import {interpolate, spring, useCurrentFrame, useVideoConfig} from "remotion";

export const C = {
  bg: "#0A1020",
  panel: "#111D30",
  panel2: "#142238",
  white: "#EDF3F8",
  muted: "#8EA0B6",
  dim: "#52657D",
  cyan: "#62E6D8",
  orange: "#FFB36B",
  violet: "#929FFF",
  green: "#91E3B0",
  red: "#FF7F7F",
  line: "rgba(155,181,210,0.22)"
};

export const font = '"PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", sans-serif';

export const clamp = (v:number, a=0, b=1) => Math.max(a, Math.min(b, v));
export const ease = (v:number) => {
  const x=clamp(v);
  return x*x*(3-2*x);
};
export const reveal = (frame:number, start:number, span=18) => ease((frame-start)/span);
export const lift = (frame:number, start:number, fps=30) => {
  const p=spring({frame:Math.max(0,frame-start),fps,config:{damping:18,stiffness:110,mass:0.9}});
  return p;
};
export const fade = (frame:number, start:number, end:number, fadeIn=12, fadeOut=12) => {
  const a=reveal(frame,start,fadeIn);
  const b=1-reveal(frame,end-fadeOut,fadeOut);
  return clamp(Math.min(a,b));
};

export const Text = ({children, size=32, color=C.white, weight=500, style={}}:{children:ReactNode,size?:number,color?:string,weight?:number,style?:CSSProperties}) => (
  <div style={{fontFamily:font,fontSize:size,color,fontWeight:weight,letterSpacing:"-0.02em",...style}}>{children}</div>
);

export const Kicker = ({children,color=C.cyan}:{children:ReactNode,color?:string}) => (
  <div style={{fontFamily:font,fontSize:22,fontWeight:700,letterSpacing:"0.18em",color,textTransform:"uppercase"}}>{children}</div>
);

export const Pill = ({children,color=C.cyan,bg}:{children:ReactNode,color?:string,bg?:string}) => (
  <div style={{display:"inline-flex",alignItems:"center",gap:10,padding:"10px 16px",borderRadius:999,border:"1px solid "+color+"55",background:bg||color+"12",color,fontFamily:font,fontSize:22,fontWeight:600,letterSpacing:"0.02em"}}>{children}</div>
);

export const Panel = ({children,style={}}:{children:ReactNode,style?:CSSProperties}) => (
  <div style={{background:"linear-gradient(145deg, rgba(24,40,62,0.92), rgba(14,25,42,0.88))",border:"1px solid rgba(157,185,216,0.18)",borderRadius:26,boxShadow:"0 24px 70px rgba(0,0,0,0.26)",...style}}>{children}</div>
);

export const Dot = ({color=C.cyan,size=12,glow=false}:{color?:string,size?:number,glow?:boolean}) => (
  <div style={{width:size,height:size,borderRadius:"50%",background:color,boxShadow:glow?"0 0 24px "+color:"none",flexShrink:0}}/>
);

export const Rule = ({color=C.line,width=100}:{color?:string,width?:number}) => (
  <div style={{height:1,width,background:color}}/>
);

export const Backdrop = ({progress=0}:{progress?:number}) => (
  <div style={{position:"absolute",inset:0,overflow:"hidden",background:"radial-gradient(ellipse at 72% 20%, rgba(44,105,128,0.20), transparent 42%), radial-gradient(ellipse at 16% 86%, rgba(71,83,145,0.14), transparent 38%), linear-gradient(135deg,#080F1D 0%,#0B1424 55%,#0A1020 100%)"}}>
    <div style={{position:"absolute",inset:0,opacity:0.12,backgroundImage:"linear-gradient(rgba(153,180,211,0.16) 1px,transparent 1px),linear-gradient(90deg,rgba(153,180,211,0.16) 1px,transparent 1px)",backgroundSize:"80px 80px"}}/>
    <div style={{position:"absolute",left:-220,top:150,width:720,height:720,borderRadius:"50%",border:"1px solid rgba(98,230,216,0.08)"}}/>
    <div style={{position:"absolute",left:-120,top:250,width:520,height:520,borderRadius:"50%",border:"1px solid rgba(98,230,216,0.06)"}}/>
    <div style={{position:"absolute",right:-260,bottom:-400,width:900,height:900,borderRadius:"50%",border:"1px solid rgba(146,159,255,0.08)"}}/>
    <div style={{position:"absolute",left:0,right:0,bottom:0,height:5,background:"rgba(255,255,255,0.07)"}}>
      <div style={{height:"100%",width:(clamp(progress)*100)+"%",background:"linear-gradient(90deg,"+C.cyan+","+C.violet+")",boxShadow:"0 0 18px rgba(98,230,216,0.55)"}}/>
    </div>
  </div>
);

export const Header = ({section,index,total=6}:{section:string,index:number,total?:number}) => (
  <div style={{position:"absolute",left:96,right:96,top:48,display:"flex",alignItems:"center",justifyContent:"space-between",zIndex:20}}>
    <div style={{display:"flex",alignItems:"center",gap:16}}>
      <div style={{width:34,height:34,border:"1px solid "+C.cyan+"88",borderRadius:10,display:"flex",alignItems:"center",justifyContent:"center",color:C.cyan,fontFamily:font,fontSize:17,fontWeight:800}}>A</div>
      <Text size={19} color={C.muted} weight={700} style={{letterSpacing:"0.16em"}}>PERSONAL AGENT / EXPLAINER</Text>
    </div>
    <div style={{display:"flex",alignItems:"center",gap:14}}>
      <Text size={18} color={C.muted} weight={600}>{section}</Text>
      <Text size={18} color={C.white} weight={700}>{String(index).padStart(2,"0")} / {String(total).padStart(2,"0")}</Text>
    </div>
  </div>
);

export const Caption = ({text,frame,duration}:{text:string,frame:number,duration:number}) => {
  const opacity=fade(frame,2,duration-2,18,18);
  const y=interpolate(reveal(frame,0,18),[0,1],[28,0]);
  return (
    <div style={{position:"absolute",left:96,right:96,bottom:66,zIndex:30,opacity,transform:"translateY("+y+"px)",minHeight:104,display:"flex",alignItems:"center"}}>
      <div style={{width:5,alignSelf:"stretch",background:C.cyan,borderRadius:8,marginRight:24,boxShadow:"0 0 18px rgba(98,230,216,0.45)"}}/>
      <Text size={34} color="#DCE6F0" weight={500} style={{lineHeight:1.48,whiteSpace:"pre-line",maxWidth:1600}}>{text}</Text>
    </div>
  );
};

export const SceneShell = ({section,index,progress,caption,frame,duration,children}:{section:string,index:number,progress:number,caption:string,frame:number,duration:number,children:ReactNode}) => (
  <div style={{position:"absolute",inset:0,overflow:"hidden",fontFamily:font}}>
    <Backdrop progress={progress}/>
    <Header section={section} index={index}/>
    {children}
    <Caption text={caption} frame={frame} duration={duration}/>
  </div>
);

export const RouteStroke = ({x1,y1,x2,y2,p=1,color=C.cyan,width=4,dash}:{x1:number,y1:number,x2:number,y2:number,p?:number,color?:string,width?:number,dash?:string}) => {
  const len=Math.hypot(x2-x1,y2-y1);
  return <svg style={{position:"absolute",inset:0,pointerEvents:"none"}} width="1920" height="1080" viewBox="0 0 1920 1080">
    <line x1={x1} y1={y1} x2={x2} y2={y2} stroke={color} strokeWidth={width} strokeLinecap="round" strokeDasharray={dash||String(len)} strokeDashoffset={len*(1-clamp(p))} opacity="0.92"/>
  </svg>;
};

export const Node = ({x,y,label,sub,number,active=0,color=C.cyan}:{x:number,y:number,label:string,sub?:string,number:string,active?:number,color?:string}) => (
  <div style={{position:"absolute",left:x-108,top:y-108,width:216,textAlign:"center",opacity:0.35+0.65*clamp(active),transform:"translateY("+((1-clamp(active))*14)+"px)"}}>
    <div style={{width:92,height:92,margin:"0 auto 20px",borderRadius:"50%",display:"flex",alignItems:"center",justifyContent:"center",border:"2px solid "+color,background:active>0.7?color+"1E":"rgba(13,26,43,0.92)",boxShadow:active>0.7?"0 0 38px "+color+"44":"none",color,fontFamily:font,fontSize:26,fontWeight:800}}>{number}</div>
    <Text size={30} weight={700} color={active>0.7?C.white:C.muted}>{label}</Text>
    {sub&&<Text size={20} color={C.muted} style={{marginTop:10,lineHeight:1.4}}>{sub}</Text>}
  </div>
);
