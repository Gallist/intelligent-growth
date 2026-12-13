# Personal Agent V2 Opening｜SPEC

## Format
- 1920 × 1080, 16:9, 30 fps
- Duration: exactly 15.0 s / 450 frames
- Output: H.264, yuv420p, AAC-LC 48 kHz stereo
- Voice: Mandarin Chinese, macOS Tingting, 185 rate
- Music and effects: original V1 music bed, ducked under voice; deterministic procedural effects

## One idea
一次航班延误，会把酒店、会议和接机等多个安排一起带偏；真正难的不是发现变化，而是把后续事项重新协调好。

## Persistent example
一趟需要协调酒店、会议和机场接送的商务行程。全片保持同一示意情境，不切换到其他例子。

## Visible change
机场航班信息 → 酒店安排 → 客户会议 → 接机安排，最后将多个依赖汇聚到一个问题：你敢把这一串事交给 AI 吗？

## Exact narration
“航班晚点两小时。酒店要改，会议要顺延，接机也得重新安排。光是通知这些人，就够你忙一圈。你敢把这一串事，都交给人工智能吗？”

## Exact on-screen copy
- “航班晚点”
- “2 小时”
- “酒店要改”
- “会议顺延”
- “接机重排”
- “一处变化，牵动三件事”
- “酒店 / 会议 / 接机”
- “你敢把这一串事，都交给 AI 吗？”

## Facts and boundaries
- The delay and all downstream changes are a hypothetical scenario, not a real flight or booking record.
- The photographs are real Unsplash photographs used as illustrative context; they are not evidence of the specific hypothetical trip.
- The route line is an explanatory diagram, not a live integration or a claim about a specific product's current capabilities.
- No flight number, actual schedule, hotel policy, booking result, or product success rate is asserted.

## Visual system
- Natural photographic backgrounds with a restrained cinematic dark grade.
- One main subject per shot; large editorial typography; one teal action colour and one amber disruption colour.
- Real photos remain photographic; do not fake a real product UI.
- Subtitles are a separate spoken-word layer; headlines add the key visual idea instead of replacing the narration.
- Frame-driven, deterministic motion; no wall-clock animation or unseeded randomness.

## Must-haves
- [ ] Six distinct visual beats in the first 15 seconds.
- [ ] A clear flight-delay conflict in the opening 1.5 seconds.
- [ ] Real photographic assets for flight, hotel, meeting, pickup, and traveller context.
- [ ] One coherent dependency diagram with three readable nodes.
- [ ] A strong final question with “AI” as the visual anchor.
- [ ] Chinese subtitles aligned to the narration and kept in a reserved lower band.
- [ ] Music ducked under narration; effects only on meaningful actions.
- [ ] No invented live data or implied real booking actions.
- [ ] Full-resolution stills, action strips, normal-speed review, decode and audio checks.

