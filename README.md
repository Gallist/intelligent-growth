# 智能增长 · Intelligent Growth

AI 原生内容生产的完整公开归档，覆盖标杆研究、脚本与分镜、代码视频、Remotion/Three.js 动效、自动质检、成片迭代和复盘。

仓库包含 640 个视频画面、6,000 多个工程文件、研究资料、生产工具和不同阶段的成片。所有视频已移除音轨，文件元数据也已清理。

## 公开范围

- 保留全部视频画面、图片、模型、组件、脚本、研究资料和成片版本。
- 移除原始录音、克隆声线、独立音频、语音转写和逐条语音时间数据。
- 移除内部日志、登录页面快照、个人账号链接、本机绝对路径和设备信息。
- 第三方代码、字体、网页快照、标杆素材和 Skills 包继续适用其原始许可证。

## 工程地图

| 路径 | 内容 |
| --- | --- |
| `production/personal-agent-explainer/` | Personal Agent 知识视频，包含脚本、分镜、声音设计、Remotion 与 Three.js 组件 |
| `production/harness-reconstruction/` | Harness 标杆逆向、模块化重建、渲染工具和逐轮质检 |
| `production/faceless-explainer/` | 不露脸知识视频的生产约定与声音工作流 |
| `production/faceless-pilot/` | 不露脸试片的渲染、字幕、音频处理和 QA 脚本 |
| `benchmarks/` | 标杆研究、切点数据、抽帧和逆向记录 |
| `codex-production/`、`local-production/` | Codex 与本地模型的渲染方案和验证记录 |
| `outputs/`、`交付成片/`、`试看成片/` | 历史迭代与交付版本 |
| `reference/`、`research/`、`reviews/` | 参考资料、研究记录和版本审阅 |
| `render/`、`storyboards/`、`work/` | 渲染实验、分镜和生产过程 |
| `喂鱼视频/` | 第三方 AI 剪辑 Skills 包，按 `CC BY-NC-SA 4.0` 使用 |

## 快速开始

需要 Node.js 20+、npm、FFmpeg/FFprobe 和 Python 3.10+。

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

Personal Agent 工程：

```bash
cd production/personal-agent-explainer
npm install
npm run preview
```

更多环境与素材说明见 [复现指南](docs/REPRODUCE.md)。

## 视频与音频

仓库中的视频保留画面和原始编码，音轨已全部移除。若要在本地恢复有声版本，请使用自己的旁白、音乐和音效重新渲染。

## 工程原则

- 以真实标杆和实际成片驱动迭代，同时区分事实、推断和主观判断。
- 先确定叙事结构与声音时间轴，再制作动画。
- 每轮记录输入、渲染结果、解码结果、黑帧与冻结检测，以及尚未通过的验收项。
- 代码、文案、视觉组件和媒体分别管理。
- 复用组件时保留来源、许可证和变更记录。

## 参与贡献

提交前请阅读 [贡献指南](CONTRIBUTING.md)。不要提交私人音频、账号信息、本机路径或未确认授权的素材。

## 许可证

本项目原创代码与文档采用 [MIT License](LICENSE)。第三方代码、字体、网页快照、媒体和 Skills 包继续适用各自许可证，详见 [第三方声明](THIRD_PARTY_NOTICES.md)。
