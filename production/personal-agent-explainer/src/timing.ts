export const FPS = 30;
export const INTRO_FRAMES = 45;
export const GAP_FRAMES = 8;
export const OUTRO_FRAMES = 150;

export const scenes = [
  { id: "01", key: "HOOK", audio: "audio/scene-01.wav", durationInFrames: 410, caption: "今天的人工智能，已经能帮你查航班、订酒店、安排日程。\n但如果航班延误、酒店要改、会议要顺延，你敢把后面这一串事都交给它吗？" },
  { id: "02", key: "PRODUCT", audio: "audio/scene-02.wav", durationInFrames: 342, caption: "一个回答问题，一个完成单次任务，\n另一个要持续管理一件事。" },
  { id: "03", key: "LOOP", audio: "audio/scene-03.wav", durationInFrames: 540, caption: "理解目标和约束；记住上下文和进度；接入真实服务；\n分清授权边界；可靠执行；最后交代结果和风险。" },
  { id: "04", key: "CASCADE", audio: "audio/scene-04.wav", durationInFrames: 377, caption: "航班延误之后，酒店、会议、接送都会发生连锁变化。\n发现变化，只是开始。" },
  { id: "05", key: "TRUST", audio: "audio/scene-05.wav", durationInFrames: 367, caption: "如果每一步都要你盯着、确认、补救，\n你并没有把事情交出去。" },
  { id: "06", key: "CLOSE", audio: "audio/scene-06.wav", durationInFrames: 397, caption: "模型能力决定它能做什么；服务连接决定它能接触什么；\n可靠性和授权边界，决定你敢交给它什么。" }
] as const;

export const SCENE_STARTS = (() => {
  let cursor = INTRO_FRAMES;
  return scenes.map((scene, index) => {
    const from = cursor;
    cursor += scene.durationInFrames + (index === scenes.length - 1 ? 0 : GAP_FRAMES);
    return from;
  });
})();

export const TOTAL_FRAMES =
  INTRO_FRAMES +
  scenes.reduce((sum, scene) => sum + scene.durationInFrames, 0) +
  GAP_FRAMES * (scenes.length - 1) +
  OUTRO_FRAMES;
