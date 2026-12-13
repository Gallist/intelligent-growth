#!/usr/bin/env python3
import json, pathlib
ROOT=pathlib.Path("$HOME/visual-video/production/personal-agent-explainer")
manifest=json.loads((ROOT/"build/audio-manifest.json").read_text())
captions=[
"今天的人工智能，已经能帮你查航班、订酒店、安排日程。\n但如果航班延误、酒店要改、会议要顺延，你敢把后面这一串事都交给它吗？",
"可以把它们理解成三种产品形态：聊天机器人回答问题，任务型智能体完成单次任务，个人智能体持续管理一件事。",
"如果要把一件事交给 AI，可以检查六个环节：理解目标和约束；记住上下文和进度；接入真实服务；分清哪些动作需要你授权；可靠执行并处理失败；最后把结果和风险交代清楚。",
"比如航班延误。它不只要发现航班变了，还要判断酒店能不能改、会议是否冲突、接送是否需要调整。发现变化，只是开始。",
"如果每一步都要你盯着、确认、补救，那你并没有把事情交出去。你只是多了一个需要管理的工具。调用工具，不等于能对结果负责。",
"模型能力决定它能做什么，服务连接决定它能接触什么，可靠性和授权边界决定你敢交给它什么。真正的门槛，不是更聪明，而是值得托付。"
]
def stamp(t):
    ms=round(t*1000)
    h=ms//3600000; ms%=3600000
    m=ms//60000; ms%=60000
    s=ms//1000; ms%=1000
    return f"{h:02}:{m:02}:{s:02},{ms:03}"
cursor=1.5
gap=8/30
rows=[]
for i,(item,caption) in enumerate(zip(manifest,captions),1):
    start=cursor; end=start+item["duration"]
    rows.append(f"{i}\n{stamp(start)} --> {stamp(end)}\n{caption}\n")
    cursor=end+(gap if i<len(manifest) else 0)
out=ROOT/"out/subtitles.srt"
out.parent.mkdir(parents=True,exist_ok=True)
out.write_text("\n".join(rows),encoding="utf-8")
print(out)
print("final speech end:",round(cursor,3))
