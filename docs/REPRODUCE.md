# 复现与素材边界

本仓库公开代码、脚本和工程说明。原始视频、真人音画、第三方标杆素材、逐字稿和恢复清单保留在私有归档中。

## 上游与来源

- <https://github.com/xiaopu-ai/xiaopu-motion-generator>，提交 `d361f2e0bac19154493be9a17ed4379b8c54436f`
- <https://github.com/OpenSenseNova/SenseNova-6.8-Code2Video>，提交 `d847ace68b51783fe21415bf2cf59c64ec8b9558`
- <https://github.com/JaronKBragg7337/spectral-gt-rs>，CC0 汽车模型来源

## 运行环境

- Node.js 20 或更新版本
- npm 10 或更新版本
- FFmpeg 与 FFprobe
- Python 3.10 或更新版本

## Harness 模板

```bash
cd production/harness-reconstruction/xiaopu-native/template
npm ci
npm run typecheck
npm run studio
```

部分镜头使用未公开的授权图片、模型或音频。请将自己的合法素材放到 `public/` 下的对应相对路径，或修改场景组件中的素材引用。

## Personal Agent 工程

```bash
cd production/personal-agent-explainer
npm install
npm run preview
```

旁白和音乐目录未随仓库发布。可使用 `build/make_voice.sh`、`build/make_music.py` 和 `build/make_srt.py` 生成本地版本。

## 质量检查

Harness 的合成、QA 和逐轮对比脚本位于 `production/harness-reconstruction/tools/`。FFmpeg、Python 虚拟环境和浏览器路径需按当前机器配置。

## 素材恢复

公开仓库不提供私有素材恢复清单，也不自动下载或恢复第三方原片。运行前请确认每项素材的版权、肖像权、声音授权和传播范围。
