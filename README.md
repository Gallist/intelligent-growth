# 智能增长 · Intelligent Growth

面向 AI 原生内容生产的开源工程，覆盖标杆研究、脚本拆解、代码视频、动效组件、自动质检和迭代复盘。

本仓库公开可复用的代码、工程结构与流程文档。原始视频、真人音画、第三方参考素材、私有逐字稿、内部日志和本机恢复数据保留在私有归档中，不随本仓库发布。

## 项目结构

| 路径 | 内容 |
| --- | --- |
| `production/personal-agent-explainer/` | Personal Agent 知识视频，包含脚本、分镜、Remotion/Three.js 组件和时间轴 |
| `production/harness-reconstruction/` | Harness 标杆研究、模块化重建、渲染工具和逐轮质检记录 |
| `production/faceless-explainer/` | 不露脸知识视频的生产约定与声音工作流 |
| `production/faceless-pilot/` | 不露脸试片的渲染、字幕、音频处理和 QA 脚本 |
| `docs/` | 复现方式、素材边界和工程说明 |

## 快速开始

需要 Node.js 20+、npm、FFmpeg/FFprobe 和 Python 3.10+。部分镜头依赖未公开的授权素材，运行前请阅读 [复现与素材边界](docs/REPRODUCE.md)。

```bash
cd production/harness-reconstruction/xiaopu-native/template
npm ci
npm run typecheck
npm run studio
```

渲染命令：

```bash
npm run render
```

Personal Agent 工程使用相同结构：

```bash
cd production/personal-agent-explainer
npm install
npm run preview
```

## 工程原则

- 以真实标杆和实际成片驱动迭代，同时保留事实、推断和主观判断的边界。
- 先确定叙事结构与声音时间轴，再制作动画，避免用估算时长代替真实音频。
- 每轮记录可复现输入、渲染结果、解码结果、黑帧与冻结检测，以及尚未通过的验收项。
- 代码、文案、视觉组件和素材分别管理。未确认授权的媒体不进入公开仓库。
- 复用组件时保留来源、许可证和变更记录。

## 素材与隐私边界

公开版不包含以下内容：

- 640 个历史视频与成片归档。
- 真人原声、人像、原始录音、逐字稿和声纹样本。
- 第三方标杆视频、截图、联系表和来源不明的图片。
- 内部日志、个人 Notion 链接、本机绝对路径和临时工作文件。
- `喂鱼视频` 第三方 Skills 包。该项目由喂鱼（sakuraoxo）以 `CC BY-NC-SA 4.0` 发布，请从其上游仓库获取。

字体文件按各自许可证保留，详见 [第三方声明](THIRD_PARTY_NOTICES.md)。

## 参与贡献

提交前请阅读 [贡献指南](CONTRIBUTING.md)。不要提交私人媒体、密钥、本机路径或未确认授权的第三方素材。

## 许可证

本项目原创代码与文档采用 [MIT License](LICENSE)。第三方代码、字体和依赖继续适用其原始许可证，详见 [第三方声明](THIRD_PARTY_NOTICES.md)。
