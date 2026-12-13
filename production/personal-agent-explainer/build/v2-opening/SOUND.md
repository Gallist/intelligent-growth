# Personal Agent V2 Opening｜SOUND

## Voice
- Narration: macOS Tingting, rate 185.
- Script: `航班晚点两小时。酒店要改，会议要顺延，接机也得重新安排。光是通知这些人，就够你忙一圈。你敢把这一串事，都交给人工智能吗？`
- Source: `public/audio/v2-opening/voice-v2-01.wav` (13.708 s).
- Word timing: `build/v2-opening/voice-timing.json`.

## Music
- Source: original project music `public/audio/music.wav`.
- 15-second cut; fade in 0.3 s, fade out 1.2 s.
- Duck music by approximately 10 dB while voice is active.

## Effects
Procedural effects generated from the local code-video `synth.py`:
- One low impact at the flight-delay reveal.
- Distinct light taps at hotel and meeting changes.
- One restrained whoosh at pickup re-planning.
- One soft chime at the final handoff question.
No repeated rapid-fire identical samples.

## Mix
- `public/audio/v2-opening/mix.wav`
- 48 kHz stereo PCM master, exactly 15.0 s.
- Target integrated loudness: -16 LUFS; true peak ceiling: -1 dBTP.

