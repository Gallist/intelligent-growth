import {registerRoot,Composition,staticFile,delayRender,continueRender,cancelRender} from "remotion";
import {KeyReelPatchR09,patchDuration} from "./KeyReelR09";
const h=delayRender("Load native fonts");Promise.all([["Noto Serif SC","NotoSerifSC/NotoSerifSC-VF.ttf"],["Noto Sans SC","NotoSansSC/NotoSansSC-VF.ttf"],["Playfair Display","PlayfairDisplay/PlayfairDisplay-VF.ttf"],["JetBrains Mono","JetBrainsMono/JetBrainsMono-VF.ttf"]].map(async ([name,path])=>{document.fonts.add(await new FontFace(name,`url("${staticFile("library/fonts/"+path)}")`,{weight:"100 900"}).load())})).then(()=>continueRender(h)).catch(cancelRender);
registerRoot(()=> <Composition id="HarnessKeyPatchR09" component={KeyReelPatchR09} durationInFrames={patchDuration} fps={30} width={1920} height={1080}/>);
