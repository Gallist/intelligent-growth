# Harness 关键能力验收片 R01
内部临摹。小普开源项目原生 Remotion，源素材、字体、组件、渲染脚本均保留。
六项能力、七段镜头，原片时间轴切片，非七分钟逐镜复刻。全部为重建画面（使用仓库原道具及独立公开网页截图），不保留原片人像。原音轨片段拼接，非声音克隆。
源工程：src/KeyReel.tsx、src/key-entry.tsx
原生渲染：bash ../scripts/render.sh --project "$PWD" --entry src/key-entry.tsx --composition HarnessKeyReel --output out/key-reel-r01/visual.mp4 --scale=0.5 --muted
合成与质检：从 harness-reconstruction 根目录运行 .workflow-venv/bin/python tools/finish_key_reel.py
素材出处：xiaopu-native/template/public/library/props/SOURCES.md；LangChain 原文与 METR 原始图表见 workflow/00-reference/SOURCES.md。
边界：汽车为2.5D照片分层与原创底盘图解，不是实际车辆CAD或真实三维拆件。数据来自原片讲述和公开METR图表，不表示16小时以上测量可靠；需保留图表限制。ASR字幕仍待逐字人工校对。
