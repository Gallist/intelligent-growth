# 共用技术渲染基础

这是技术骨架，不是格掌门风格预设。旧项目未修改。

运行：`python3 render/render.py render/technical-test-plan.json render/technical-test.mp4`

输入 `segments[]`：`source_start`、`source_end`（秒）、`headline`、`visual_kind`、`visual_labels`。目前 visual_kind 记录于时间轴，实际视觉层只有静态卡片；最终标杆设计应另增图表/动效，而不能把这个占位画布冒充风格复刻。

可选 `source_path`、`subtitle_path`；`canvas` 可覆盖 width、height、fps、speaker_height、crop、background、headline_y、labels_y、subtitle_y、font_size。默认720×1280、30fps，人物上区/信息下区。默认裁切1140:1080:150:680，移除已检查帧的旧标题与底字幕；完整成片还须检查人物运动与字幕位置。

源片保留原声，不调速、不配音。每段时长取最近完整帧，实际出点及误差记录于输出同名-work/actual-clock.json；字幕依据源时间区间映射到成片，保存mapped-subtitles.json。单段中间件H264+PCM，合并时仅音频转AAC，避免多次音频有损编码。片段以原视频时间截取；非零入点多段仍需后续边界验证。

## 已实际验证

- 技术试片2.000秒、60帧、720×1280；视频和音频轨各2.000秒，48kHz。
- 中间音轨96000采样，与源音轨经过相同起点/重采样/裁切处理的PCM MD5一致：fed1b4c0b75959e871718d0d7dfb0f4d。
- 1.2秒截图已目视核对中文、标点、字幕。旧项目eva-ming字体缺部分标点，已改用系统STHeiti Medium，避免方框字；保留旧字体副本但当前不使用。
- 运行ffmpeg为nice 10、2编码线程、1滤镜线程。

## 标杆观看后升级

已查看 reference/contact-sheet.jpg。`visual_kind` 现真实支持 talking_head、steps、contrast、chain：真人主体与短白标题；黑底线框图卡、橙绿紫强调、箭头、右上圆形动态人像。卡片依次轻微延迟出现。`render/multisegment-test.mp4`为四模式8秒技术样例（音视频各8秒/240帧）。

真人默认方案为保持比例的干净人物区域加上下模糊延展。第二方案在canvas配置 `portrait_mode: "full"`、`subtitle_y:850`，以1068:1900:186:650等比裁切铺满竖画面，y800–950黑带覆盖源烧录字幕。`portrait-full-test.mp4`检查了源5/25/52/75秒四位置，截图为`portrait-full-test-contact.png`。94%不透明度实测会残留旧字，故黑带改为完全不透明。此限制来自带字源片，不应声称可以达到标杆完全无底白字效果。

`portrait_crop`可于canvas或单segment覆盖。当前字幕带坐标按720×1280设计，换分辨率需对应调整。正式成片需完整抽帧检查原字幕是否始终处于遮盖范围，及切换处语义连续性。
