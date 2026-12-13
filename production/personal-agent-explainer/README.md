# Personal Agent｜代码视频制作工程

这是原创知识讲解代码视频工程，不是已有视频二创项目。

## Quick start

1. 本项目使用用户 Mac 上已安装的 Remotion 依赖（node_modules 为本机依赖目录的符号链接）。
2. 旁白分段位于 public/audio/，音乐位于 public/audio/music.wav。
3. 渲染命令：

```bash
./node_modules/.bin/remotion render src/index.tsx PersonalAgent out/final.mp4 --codec=h264 --crf=18 --concurrency=2 --browser-executable="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome" --audio-codec=aac --audio-bitrate=192k
```

## Project map

- SPEC.md：制作规格与质量要求
- SCRIPT.md：旁白脚本
- STRUCTURE.md：镜头结构与时间轴
- FACTS.md：事实边界
- SOUND.md：声音设计
- src/common.tsx：视觉组件与风格系统
- src/scenes.tsx：六个场景
- src/Video.tsx：时间轴、旁白与背景音乐
- src/timing.ts：实测音频对应的帧数
- public/audio/：独立旁白与原创音乐
- out/final.mp4：最终成片
- out/subtitles.srt：字幕文件
- out/qa/：自动质检报告

## Notes

- 六步闭环是本片归纳的解释框架，不是行业标准或嘉宾原话。
- 航班延误为说明跨事项依赖的示意案例。
- 本片不使用未经核验的市场统计数据。
