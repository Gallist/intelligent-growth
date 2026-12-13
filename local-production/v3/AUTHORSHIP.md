# 本地 V3 作者与修订链

- 核心剪辑决定由本机 SenseNova-6.8-Code2Video Q4_K_M 真实返回。服务身份、1401-token提示、完整请求/响应、189秒首次生成、语义自修、局部patch均保留本目录。
- 本地模型首次计划有5标签/越界时序；第二计划结构通过但人名图卡和图卡占比错误；未将这些当作可交付。第三次以局部replacement请求让同模型自行修改原index3/index5，得到最终12段。
- Codex提出真实V2审片反馈和共享制作约束，执行确定性的合并。不是Codex填写最终片段后冒称模型产出。
- 模型patch把专业段label与时间写成对象数组；render-plan.json仅把其label文字和唯一时间值无损展平成公共字段数组。原plan.json、patch.json和serialization-normalization.json保留，可核对字值均未改。
- B视觉分镜与Pillow/ffmpeg公共渲染器由Codex制作，两条路线共享；所以本版准确名称是“本地模型剪辑决策版”，不能声称全部分析、渲染实现、程序修复皆本地模型独立完成。
- V3独立renderer快照只固定任务根路径并添加末视频帧tpad包装，以处理源片尾1帧舍入差；不改源音、不换人脸、不增录原话。
