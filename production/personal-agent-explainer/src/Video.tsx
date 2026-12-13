import React from "react";
import {AbsoluteFill, Audio, Composition, Sequence, staticFile} from "remotion";
import {FPS, INTRO_FRAMES, GAP_FRAMES, OUTRO_FRAMES, TOTAL_FRAMES, scenes} from "./timing";
import {Intro, Scene1, Scene2, Scene3, Scene4, Scene5, Scene6, Outro} from "./scenes";

const components=[Scene1,Scene2,Scene3,Scene4,Scene5,Scene6];

const Main:React.FC=()=>{
  let cursor=INTRO_FRAMES;
  const sequenceData=scenes.map((scene,index)=>{
    const from=cursor;
    const duration=scene.durationInFrames+(index===scenes.length-1?0:GAP_FRAMES);
    cursor+=duration;
    return {scene,index,from,duration};
  });
  const outroFrom=TOTAL_FRAMES-OUTRO_FRAMES;
  return <AbsoluteFill style={{backgroundColor:"#0A1020"}}>
    <Audio src={staticFile("audio/music.wav")} volume={0.45}/>
    <Sequence from={0} durationInFrames={INTRO_FRAMES}>
      <Intro/>
    </Sequence>
    {sequenceData.map(({scene,index,from,duration})=>{
      const Component=components[index];
      return <Sequence key={scene.id} from={from} durationInFrames={duration}>
        <Component/>
        <Audio src={staticFile(scene.audio)} volume={0.98}/>
      </Sequence>;
    })}
    <Sequence from={outroFrom} durationInFrames={OUTRO_FRAMES}>
      <Outro/>
    </Sequence>
  </AbsoluteFill>;
};

export const Root:React.FC=()=>(
  <Composition
    id="PersonalAgent"
    component={Main}
    durationInFrames={TOTAL_FRAMES}
    width={1920}
    height={1080}
    fps={FPS}
  />
);
