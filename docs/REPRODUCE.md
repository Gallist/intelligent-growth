# 复现指南

本仓库保留完整工程树和视频画面。公开版已移除原始音频、语音转写、个人账号信息、本机路径和内部日志。

## 运行环境

- Node.js 20 或更新版本
- npm 10 或更新版本
- FFmpeg 与 FFprobe
- Python 3.10 或更新版本
- 部分 Remotion 镜头需要 Chrome 或 Chromium

## Harness 模板

```bash
cd production/harness-reconstruction/xiaopu-native/template
npm ci
npm run typecheck
npm run studio
```

渲染：

```bash
npm run render
```

## Personal Agent 工程

```bash
cd production/personal-agent-explainer
npm install
npm run preview
```

工程中的音频文件未随仓库发布。可以重新生成旁白和音乐，或放入自己的合法音频后重新渲染。

## 历史视频

历史 MP4、MOV、MKV 和 WebM 文件已保留视频流并移除音轨。需要有声版本时，请使用本地音频重新封装或重新渲染。

## 质量检查

Harness 的合成、QA 和逐轮对比脚本位于 `production/harness-reconstruction/tools/`。FFmpeg、Python 虚拟环境和浏览器路径需按当前机器配置。

## 上游与来源

- <https://github.com/xiaopu-ai/xiaopu-motion-generator>
- <https://github.com/OpenSenseNova/SenseNova-6.8-Code2Video>
- <https://github.com/JaronKBragg7337/spectral-gt-rs>
- <https://github.com/sakuraoxo-clio/weiyu-vibevideo-skills>

第三方素材的使用条件见 [第三方声明](../THIRD_PARTY_NOTICES.md)。
