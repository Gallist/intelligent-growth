# 本地路线执行约定

目前只准备模板和校验器，未生成V1。标杆分析到位后再填充prompt-template.md。

调用现有 http://127.0.0.1:18081/v1/chat/completions，model=SenseNova-6.8-Code2Video；服务已通过真实短JSON测试。
每轮独立目录V1/V2/V3，保存填充后的prompt.md、完整request.json、未修改response.json、原样提取的decisions.json、校验结果、耗时及渲染反馈。
只允许剥离模型输出首尾Markdown代码围栏以解析JSON，不能修改字段、文案、时间或决策后冒称本地模型原输出。失败则保留失败记录，将校验错误回传本地模型修复，并记录每次请求与响应。

运行校验：python3 validate_decisions.py V1/decisions.json。校验器只验证结构、原片边界、顺序和文字长度；不代表原意、视觉匹配、断句或标杆质量已通过。必须人工/Agent对照源片与成片复核，问题回传模型下一轮。

模型服务器与另一聊天独立端口，但共享物理内存，不应并行启动第二份权重。当前服务由本任务持有；完成后由主Agent决定关闭。
