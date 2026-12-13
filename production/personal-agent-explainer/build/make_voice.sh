#!/bin/zsh
set -euo pipefail
ROOT="$HOME/visual-video/production/personal-agent-explainer"
mkdir -p "$ROOT/public/audio"
say -v Tingting -r 185 -o "$ROOT/public/audio/scene-01.aiff" "今天的人工智能，已经能帮你查航班、订酒店、安排日程。但如果航班延误、酒店要改、会议要顺延，你敢把后面这一串事都交给它吗？"
say -v Tingting -r 185 -o "$ROOT/public/audio/scene-02.aiff" "可以把它们理解成三种产品形态：聊天机器人回答问题，任务型智能体完成单次任务，个人智能体持续管理一件事。"
say -v Tingting -r 185 -o "$ROOT/public/audio/scene-03.aiff" "如果要把一件事交给 AI，可以检查六个环节：理解目标和约束；记住上下文和进度；接入真实服务；分清哪些动作需要你授权；可靠执行并处理失败；最后把结果和风险交代清楚。"
say -v Tingting -r 185 -o "$ROOT/public/audio/scene-04.aiff" "比如航班延误。它不只要发现航班变了，还要判断酒店能不能改、会议是否冲突、接送是否需要调整。发现变化，只是开始。"
say -v Tingting -r 185 -o "$ROOT/public/audio/scene-05.aiff" "如果每一步都要你盯着、确认、补救，那你并没有把事情交出去。你只是多了一个需要管理的工具。调用工具，不等于能对结果负责。"
say -v Tingting -r 185 -o "$ROOT/public/audio/scene-06.aiff" "模型能力决定它能做什么，服务连接决定它能接触什么，可靠性和授权边界决定你敢交给它什么。真正的门槛，不是更聪明，而是值得托付。"
for f in "$ROOT"/public/audio/scene-*.aiff; do
  afconvert -f WAVE -d LEI16@48000 "$f" "${f%.aiff}.wav"
done
python3 - <<'PY'
import json, pathlib, re, subprocess
root=pathlib.Path("$HOME/visual-video/production/personal-agent-explainer")
rows=[]
for i in range(1,7):
    f=root/f"public/audio/scene-{i:02d}.wav"
    info=subprocess.run(["afinfo",str(f)],capture_output=True,text=True).stdout
    m=re.search(r"estimated duration:\s*([0-9.]+) sec",info) or re.search(r"duration:\s*([0-9.]+) sec",info)
    if not m: raise RuntimeError("Could not measure "+str(f)+"\n"+info)
    rows.append({"id":f"scene-{i:02d}","file":f"audio/scene-{i:02d}.wav","duration":float(m.group(1))})
(root/"build/audio-manifest.json").write_text(json.dumps(rows,ensure_ascii=False,indent=2))
print(json.dumps(rows,ensure_ascii=False,indent=2))
print("Total speech seconds:",sum(x["duration"] for x in rows))
PY
