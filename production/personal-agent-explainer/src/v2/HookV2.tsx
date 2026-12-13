import React from "react";
import {
  AbsoluteFill, Audio, Composition, Easing, Img, Sequence,
  interpolate, staticFile, useCurrentFrame
} from "remotion";

const W = 1920;
const H = 1080;
const FPS = 30;
const DURATION = 450;
const FONT = '"PingFang SC", "Hiragino Sans GB", "Microsoft YaHei", sans-serif';
const WHITE = "#F4F1E9";
const TEAL = "#83E8D8";
const AMBER = "#FFB16D";
const DARK = "#07111C";

const clamp = (v:number) => Math.max(0, Math.min(1, v));
const enter = (f:number, span=10) => interpolate(f,[0,span],[0,1],{
  extrapolateLeft:"clamp",extrapolateRight:"clamp",easing:Easing.out(Easing.cubic)
});
const lift = (f:number, span=12) => interpolate(f,[0,span],[38,0],{
  extrapolateLeft:"clamp",extrapolateRight:"clamp",easing:Easing.out(Easing.cubic)
});

const Grain:React.FC = () => (
  <svg style={{position:"absolute",inset:0,width:"100%",height:"100%",opacity:0.075,pointerEvents:"none"}}>
    <filter id="v2-grain">
      <feTurbulence type="fractalNoise" baseFrequency="0.82" numOctaves="2" seed="13" stitchTiles="stitch"/>
      <feColorMatrix type="saturate" values="0"/>
    </filter>
    <rect width="100%" height="100%" filter="url(#v2-grain)" opacity="0.34"/>
  </svg>
);

const PhotoBase:React.FC<{file:string;position?:string;zoom?:number;dark?:number}> = ({file,position="center",zoom=1.08,dark=0.48}) => {
  const f=useCurrentFrame();
  const scale=interpolate(f,[0,120],[1.015,zoom],{extrapolateRight:"clamp",easing:Easing.out(Easing.cubic)});
  return <AbsoluteFill>
    <Img src={staticFile(file)} style={{
      width:"100%",height:"100%",objectFit:"cover",objectPosition:position,
      transform:`scale(${scale})`,filter:"saturate(.86) contrast(1.08) brightness(.84)"
    }}/>
    <AbsoluteFill style={{background:`linear-gradient(90deg,rgba(4,9,15,${dark+.18}) 0%,rgba(4,9,15,${dark*.54}) 54%,rgba(4,9,15,${dark+.12}) 100%),linear-gradient(0deg,rgba(4,9,15,.68) 0%,transparent 44%,rgba(4,9,15,.18) 100%)`}}/>
    <AbsoluteFill style={{boxShadow:"inset 0 0 220px rgba(0,0,0,.42)"}}/>
    <Grain/>
  </AbsoluteFill>;
};

const ScenarioMark:React.FC = () => (
  <div style={{position:"absolute",right:116,top:86,zIndex:10,fontFamily:FONT,fontSize:28,
    letterSpacing:"0.16em",fontWeight:700,color:"rgba(244,241,233,.68)"}}>
    SCENARIO / 情境示意
  </div>
);

type PhotoTitleProps = {
  file:string;from:number;duration:number;kicker:string;headline:string;accentText?:string;
  position?:string;accent?:string;size?:number;subline?:string;dark?:number;
};
const PhotoTitleInner:React.FC<Omit<PhotoTitleProps,"from"|"duration"> & {duration:number}> = ({
  file,duration,kicker,headline,accentText,position="center",accent=TEAL,size=126,subline,dark=.48
}) => {
  const f=useCurrentFrame();
  const opacity=enter(f,9);
  const y=lift(f,12);
  return <AbsoluteFill>
    <PhotoBase file={file} position={position} dark={dark}/>
    <ScenarioMark/>
    <div style={{position:"absolute",left:132,top:238,zIndex:5,opacity,transform:`translateY(${y}px)`}}>
      <div style={{fontFamily:FONT,fontSize:28,fontWeight:800,letterSpacing:"0.2em",color:accent,textTransform:"uppercase"}}>
        {kicker}
      </div>
      <div style={{fontFamily:FONT,fontSize:size,fontWeight:900,letterSpacing:"-0.055em",lineHeight:1.13,
        color:WHITE,textShadow:"0 8px 36px rgba(0,0,0,.36)",marginTop:28}}>
        {headline}
      </div>
      {accentText&&<div style={{fontFamily:FONT,fontSize:178,fontWeight:900,letterSpacing:"-0.06em",
        color:accent,lineHeight:1.04,marginTop:2,textShadow:"0 0 42px rgba(255,177,109,.18)"}}>
        {accentText}
      </div>}
      {subline&&<div style={{fontFamily:FONT,fontSize:30,fontWeight:600,letterSpacing:"0.12em",
        color:"rgba(244,241,233,.74)",marginTop:24}}>{subline}</div>}
      <div style={{width:150,height:4,background:accent,marginTop:34,boxShadow:`0 0 22px ${accent}66`}}/>
    </div>
  </AbsoluteFill>;
};
const PhotoTitle:React.FC<PhotoTitleProps> = ({from,duration,...props}) => (
  <Sequence from={from} durationInFrames={duration}>
    <PhotoTitleInner {...props} duration={duration}/>
  </Sequence>
);

const CaptionInner:React.FC<{text:string;duration:number}> = ({text,duration}) => {
  const f=useCurrentFrame();
  const opacity=clamp(Math.min(enter(f,7),1-interpolate(f,[duration-7,duration],[0,1],{extrapolateLeft:"clamp",extrapolateRight:"clamp"})));
  return <AbsoluteFill style={{justifyContent:"flex-end",padding:"0 112px 48px",pointerEvents:"none"}}>
    <div style={{height:92,display:"flex",alignItems:"center",padding:"0 30px",
      background:"linear-gradient(90deg,rgba(3,8,14,.84),rgba(3,8,14,.56) 72%,rgba(3,8,14,0))",
      borderLeft:"5px solid "+TEAL,opacity,transform:`translateY(${lift(f,9)}px)`}}>
      <div style={{fontFamily:FONT,fontSize:34,fontWeight:550,color:WHITE,letterSpacing:"-.018em",lineHeight:1.35}}>
        {text}
      </div>
    </div>
  </AbsoluteFill>;
};

const Caption:React.FC<{from:number;duration:number;text:string}> = ({from,duration,text}) => (
  <Sequence from={from} durationInFrames={duration}>
    <CaptionInner text={text} duration={duration}/>
  </Sequence>
);

const Cascade:React.FC = () => {
  const f=useCurrentFrame();
  const progress=interpolate(f,[5,94],[0,1],{extrapolateLeft:"clamp",extrapolateRight:"clamp",easing:Easing.out(Easing.cubic)});
  const nodes=[{x:470,label:"酒店",sub:"STAY"},{x:960,label:"会议",sub:"MEETING"},{x:1450,label:"接机",sub:"PICKUP"}];
  const active=(at:number)=>enter(f-at,10);
  return <AbsoluteFill>
    <PhotoBase file="assets/v2/travelers-departure-board.jpg" position="center 46%" zoom={1.095} dark={.68}/>
    <ScenarioMark/>
    <div style={{position:"absolute",left:128,top:150,zIndex:5,opacity:enter(f,10),transform:`translateY(${lift(f,12)}px)`}}>
      <div style={{fontFamily:FONT,fontSize:28,fontWeight:800,letterSpacing:".2em",color:TEAL}}>ONE CHANGE / THREE CONSEQUENCES</div>
      <div style={{fontFamily:FONT,fontSize:94,fontWeight:900,color:WHITE,letterSpacing:"-.055em",marginTop:20,textShadow:"0 8px 32px rgba(0,0,0,.3)"}}>
        一处变化，牵动三件事
      </div>
    </div>
    <svg viewBox="0 0 1920 1080" width="1920" height="1080" style={{position:"absolute",inset:0,zIndex:4}}>
      <path d="M250 620 C430 475 650 475 810 620 S1120 760 1280 620 S1510 485 1680 620"
        fill="none" stroke="rgba(131,232,216,.22)" strokeWidth="18" strokeLinecap="round"/>
      <path d="M250 620 C430 475 650 475 810 620 S1120 760 1280 620 S1510 485 1680 620"
        fill="none" stroke={TEAL} strokeWidth="4" strokeLinecap="round"
        strokeDasharray="1900" strokeDashoffset={1900*(1-progress)}/>
      {nodes.map((n,i)=>{
        const p=active(17+i*24);
        return <g key={n.label} opacity={p}>
          <circle cx={n.x} cy="620" r="48" fill="rgba(5,16,26,.82)" stroke={TEAL} strokeWidth="3"/>
          <circle cx={n.x} cy="620" r="9" fill={TEAL}/>
          <circle cx={n.x} cy="620" r="58" fill="none" stroke={TEAL} strokeWidth="1" opacity=".28"/>
        </g>;
      })}
    </svg>
    {nodes.map((n,i)=>{
      const p=active(17+i*24);
      return <div key={n.label} style={{position:"absolute",left:n.x-120,top:710,zIndex:6,width:240,textAlign:"center",
        opacity:p,transform:`translateY(${(1-p)*22}px)`}}>
        <div style={{fontFamily:FONT,fontSize:74,fontWeight:900,color:WHITE,letterSpacing:"-.04em",textShadow:"0 8px 26px rgba(0,0,0,.42)"}}>{n.label}</div>
        <div style={{fontFamily:FONT,fontSize:28,fontWeight:800,letterSpacing:".22em",color:TEAL,marginTop:10}}>{n.sub}</div>
      </div>;
    })}
  </AbsoluteFill>;
};

const CascadeSequence:React.FC = () => (
  <Sequence from={192} durationInFrames={112}><Cascade/></Sequence>
);

const Question:React.FC = () => {
  const f=useCurrentFrame();
  const aiScale=interpolate(f,[0,18],[.88,1],{extrapolateRight:"clamp",easing:Easing.out(Easing.back(1.12))});
  const line=interpolate(f,[8,42],[0,1],{extrapolateLeft:"clamp",extrapolateRight:"clamp",easing:Easing.out(Easing.cubic)});
  return <AbsoluteFill>
    <PhotoBase file="assets/v2/airport-travelers-luggage.jpg" position="center 48%" zoom={1.08} dark={.65}/>
    <ScenarioMark/>
    <div style={{position:"absolute",left:132,top:235,zIndex:6}}>
      <div style={{fontFamily:FONT,fontSize:28,fontWeight:800,letterSpacing:".2em",color:TEAL,opacity:enter(f,10)}}>
        THE HANDOFF TEST / 托付测试
      </div>
      <div style={{fontFamily:FONT,fontSize:84,fontWeight:850,color:WHITE,letterSpacing:"-.055em",lineHeight:1.22,
        marginTop:36,opacity:enter(f,14),transform:`translateY(${lift(f,14)}px)`,textShadow:"0 10px 34px rgba(0,0,0,.4)"}}>
        你敢把这一串事，
      </div>
      <div style={{display:"flex",alignItems:"baseline",gap:22,marginTop:4,opacity:enter(f,18)}}>
        <div style={{fontFamily:FONT,fontSize:80,fontWeight:850,color:WHITE,letterSpacing:"-.055em"}}>都交给</div>
        <div style={{fontFamily:"Arial, sans-serif",fontSize:228,fontWeight:900,color:TEAL,letterSpacing:"-.08em",
          lineHeight:1,transform:`scale(${aiScale})`,transformOrigin:"left bottom",textShadow:"0 0 48px rgba(131,232,216,.28)"}}>AI</div>
        <div style={{fontFamily:FONT,fontSize:76,fontWeight:850,color:WHITE}}>吗？</div>
      </div>
      <div style={{height:4,width:560,background:"rgba(131,232,216,.24)",marginTop:36,overflow:"hidden"}}>
        <div style={{height:"100%",width:(line*100)+"%",background:TEAL,boxShadow:"0 0 22px rgba(131,232,216,.7)"}}/>
      </div>
    </div>
    <div style={{position:"absolute",right:132,bottom:230,zIndex:5,fontFamily:FONT,fontSize:28,fontWeight:700,
      color:"rgba(244,241,233,.68)",letterSpacing:".14em",textAlign:"right",lineHeight:1.8}}>
      HOTEL　/　MEETING　/　PICKUP
    </div>
  </AbsoluteFill>;
};

const QuestionSequence:React.FC = () => (
  <Sequence from={304} durationInFrames={146}><Question/></Sequence>
);

const V2Main:React.FC = () => (
  <AbsoluteFill style={{backgroundColor:DARK,fontFamily:FONT}}>
    <Audio src={staticFile("audio/v2-opening/mix.wav")} volume={1}/>
    <PhotoTitle from={0} duration={55} file="assets/v2/airport-departure-board.jpg"
      position="center 50%" kicker="FLIGHT / 01" headline="航班晚点" accentText="2 小时" accent={AMBER} size={104} dark={.56}/>
    <PhotoTitle from={55} duration={40} file="assets/v2/hotel-lobby.jpg"
      position="center 45%" kicker="HOTEL / 02" headline="酒店要改" accent={TEAL} size={132} subline="STAY / CHANGE" dark={.58}/>
    <PhotoTitle from={95} duration={43} file="assets/v2/business-meeting.jpg"
      position="center 46%" kicker="MEETING / 03" headline="会议顺延" accent={TEAL} size={132} subline="MEETING / RESCHEDULE" dark={.58}/>
    <PhotoTitle from={138} duration={54} file="assets/v2/airport-taxi.jpg"
      position="center 56%" kicker="PICKUP / 04" headline="接机重排" accent={AMBER} size={132} subline="TRANSFER / REBOOK" dark={.62}/>
    <CascadeSequence/>
    <QuestionSequence/>
    <Caption from={0} duration={55} text="航班晚点两小时。"/>
    <Caption from={55} duration={137} text="酒店要改，会议要顺延，接机也得重新安排。"/>
    <Caption from={192} duration={112} text="光是通知这些人，就够你忙一圈。"/>
    <Caption from={304} duration={110} text="你敢把这一串事，都交给人工智能吗？"/>
  </AbsoluteFill>
);

export const V2Root:React.FC = () => (
  <Composition id="PersonalAgentHookV2" component={V2Main} durationInFrames={DURATION} width={W} height={H} fps={FPS}/>
);

