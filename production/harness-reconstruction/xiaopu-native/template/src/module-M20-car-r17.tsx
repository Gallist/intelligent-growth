import React from "react";
import {AbsoluteFill,Composition,registerRoot,useCurrentFrame,Freeze} from "remotion";
import {CarStageR13} from "./CarStageR13";
const Scene:React.FC=()=>{const f=useCurrentFrame();const frame=Math.round(113-113*Math.min(1,Math.max(0,(f-15)/112)));return <AbsoluteFill style={{background:"#eae6d9"}}><AbsoluteFill style={{top:112,height:920}}><Freeze frame={frame}><CarStageR13/></Freeze></AbsoluteFill></AbsoluteFill>};
registerRoot(()=> <Composition id="M20CarReassembly" component={Scene} durationInFrames={144} fps={30} width={1920} height={1080}/>);

