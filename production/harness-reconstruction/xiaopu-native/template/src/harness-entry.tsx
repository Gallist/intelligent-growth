import {registerRoot, Composition, staticFile, delayRender, continueRender, cancelRender} from "remotion";
import {HarnessMain} from "./HarnessMain";
const fonts=[["Noto Serif SC","library/fonts/NotoSerifSC/NotoSerifSC-VF.ttf","100 900"],["Noto Sans SC","library/fonts/NotoSansSC/NotoSansSC-VF.ttf","100 900"],["Playfair Display","library/fonts/PlayfairDisplay/PlayfairDisplay-VF.ttf","100 900"],["JetBrains Mono","library/fonts/JetBrainsMono/JetBrainsMono-VF.ttf","100 900"]];
const h=delayRender("Load checked-in Xiaopu fonts");
Promise.all(fonts.map(async ([family,path,weight])=>{const face=new FontFace(family,`url("${staticFile(path)}")`,{weight});document.fonts.add(await face.load());})).then(()=>continueRender(h)).catch(cancelRender);
registerRoot(()=> <Composition id="HarnessNative" component={HarnessMain} durationInFrames={12649} fps={30} width={1920} height={1080}/>);

