# Harness 原片｜逆向工程 V0.1

原始链接：https://www.douyin.com/video/7711408180730858762
本地源文件：$HOME/visual-video/benchmarks/xiaopu-harness-2026-11-24/xiaopu-harness.mp4
规格：1920×1080 / 30fps / 421.628秒。141张三秒抽帧；115个scene>0.19候选点（不等于镜头数）。以原音轨为时钟；ASR 有误识别，不直接作字幕真源。

## 核心规律
- 叙事链：现象与证据→定义→组成→人的工作→趋势→实际面试题→总结。
- 视觉母题：汽车/发动机→内圈工具循环→外圈四分区；每次返回母题都改变状态，不是重复展示。
- 画面分工：原始资料证明事实；图解解释机制；真人承担人格/结尾；字幕负责听懂。暗场、暖纸、终端黑底三种底板交替。
- 排版：压缩衬线中文标题、英文副标题、红/黄强调、灰色低对比背景、粒子噪点和轻微暗角；真实素材有局部高亮、景深、阴影、边框。
- 动效：证据快切、视线聚焦、数字跳变、物件装拆、路径绘制、环图复用、章卡、局部放大。
- 声音：保留原混合音轨，不冒称已分离干声；真人原片只保留经确认的片段。其他画面不能用原片当成重建完成的假证据。

## 章节级镜头资产地图
|时间（秒）|章节|画面状态与素材|候选组件（需逐个核验）|进度|
|---|---|---|---|---|
|0–19.6667|开场证据蒙太奇|关键词高亮→文章/访谈/会议/面试帖→词汇疑问；快切、聚焦、时间标签。真人采访保留，非人像段逐镜重建。|article-zoom,news-card,corner-label,text-fx|待精标|
|19.6667–26|关键词星图|黑底，中心 Harness，词汇标签按口播逐个点亮并产生层次。|kinetic-text-stack,layer-stack,titlefx|试制|
|26–30.6|作者口播|原始露脸画面及音轨保留；现有叠字一起保留。|source clip|试制保留|
|30.6–36.3333|核心公式与爆炸物件|汽车完整体→车身/底盘/发动机分离→公式。真实三维素材待寻源。|prop-actions,layer-stack,titlefx|试制（矢量替代）|
|36.3333–43.9|核心概念环|大脑/指令/工具/记忆呈现→循环→抽出模型→剩余形成 Harness。|loop-ring-outro,layer-stack|试制|
|43.9–48.8|定义出处|LangChain 原文放大，重要短句高亮；文章角标与景深。|article-zoom,magnifier-lens|待做|
|48.8–58.6333|马具隐喻|马与马具实物素材→标注→大字定名；人物画面保留与非人物素材重建边界待精标。|concrete-gallery,chapter-tag|待做|
|58.6333–73.4|产品举例|Codex、Claude Code、DeepSeek 界面；Codex 说明文档逐步放大关键词。|terminal-window,screen-stage,article-zoom|待做|
|73.4–89.1|模型与 Harness 可替换|芯片安装、DeepSeek 适配公告、TRAE 模型选择菜单；乘数数字与选中态。|concrete-gallery,desktop-ui-kit,chart-draw-glow|待做|
|89.1–99.6333|同模型表现对照|排行榜局部→大数字变化→爆炸汽车回扣。|rank-list,chart-draw-glow,prop-actions|待做|
|99.6333–111.167|第二章与 Codex 说明|编号02→终端→文档行数计数→模型物件。|chapter-title-3d,terminal-window,article-zoom|待做|
|111.167–132.433|内外两层|工具循环逐项添加→外圈四分区；复用中心发动机。|loop-ring-outro,blueprint-kit|待做|
|132.433–160.333|约束|终端错误高亮→沙箱玻璃罩→权限弹窗→提示词与代码对照→温度→队列锁。|terminal-window,concrete-gallery,chart-draw-glow|待做|
|160.333–189.5|告知|外圈高亮→AGENTS.md 文件→100行地图→Skill书架→上下文进度条。|article-zoom,paper-desk-kit,seg-timer|待做|
|189.5–217.167|验证|外圈定位→检查文档与测试→三次限制→自批试卷→二维码案例与扫描门。|article-zoom,terminal-window,pipeline-flow|待做|
|217.167–238.833|纠正|环图高亮→原始文章→规则文件更新计数→回收四象限。|article-zoom,chart-draw-glow,loop-ring-outro|待做|
|238.833–248.6|每轮递送|多份文档复制、规则条目同步递送给模型。|pipeline-flow,layer-stack|待做|
|248.6–272.567|第三章 人的工作|原文起名→日期接力→代码实验大数字→搭环境/定规矩/写检查→骑马隐喻。|chapter-tag,article-zoom,chart-draw-glow,terminal-window|待做|
|272.567–309.5|为什么现在|年份时间轴→任务规模增长→METR图表→人类阶梯→三层同心环。|paper-desk-kit,chart-draw-glow,layer-stack|待做|
|309.5–318.067|第四章 模型增强|Anthropic 原文聚焦→环内工具删减，外围变薄。|article-zoom,loop-ring-outro|待做|
|318.067–331.2|真人访谈|Boris Cherny 原访谈画面，原声与叠字保留。|source clip|待精标|
|331.2–355.333|极简与边界|Pi 原文和工具数量→模型能力与环厚度变化→规则文本→对比图表。|article-zoom,loop-ring-outro,chart-draw-glow|待做|
|355.333–366.833|资产复用与应用|Claude Code与Codex环图双列→规则资产跨工具→面试帖。|layer-stack,pipeline-flow,article-zoom|待做|
|366.833–382.4|面试题一|问题纸卡→公式→外圈四分区→温度案例回放。|news-card,loop-ring-outro|待做|
|382.4–392.667|面试题二|零件爆炸图→完整汽车→原文证据。|prop-actions,article-zoom|待做|
|392.667–401.833|面试题三|问题卡→环图拆减→安全/权限/检查保留。|loop-ring-outro,news-card|待做|
|401.833–421.628005|作者总结|原始露脸口播及既有画面保留；需确认末尾边界。|source clip|待精标|

## 证据与限制
- 三秒联系表与切换候选点位于 $HOME/visual-video/benchmarks/xiaopu-harness-2026-11-24/reverse；精确镜头边界、采访片段及字幕需逐帧检查。
- 原文候选 LangChain：https://www.langchain.com/blog/the-anatomy-of-an-agent-harness 。其他文档/3D素材尚未逐项查证或下载。
- 开源工具来源：https://github.com/xiaopu-ai/xiaopu-motion-generator 。组件映射是工程选择，不是已证实作者使用的具体实现。
- 内部学习副本；不公开上传含他人原声和真人画面的练习版本。

