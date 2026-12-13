#!/bin/zsh
set -euo pipefail
ROOT="$HOME/visual-video/production/personal-agent-explainer"
FFMPEG="$ROOT/build/binaries/ffmpeg"
FFPROBE="$ROOT/build/binaries/ffprobe"
VIDEO="$ROOT/out/final.mp4"
mkdir -p "$ROOT/out/qa"
"$FFPROBE" -v error -show_entries format=duration,size:stream=codec_name,width,height,avg_frame_rate,pix_fmt,sample_rate,channels -of json "$VIDEO" > "$ROOT/out/qa/summary.json"
"$FFMPEG" -v error -i "$VIDEO" -f null - 2> "$ROOT/out/qa/decode-errors.log"
"$FFMPEG" -hide_banner -i "$VIDEO" -vf "blackdetect=d=0.20:pix_th=0.005" -an -f null - 2> "$ROOT/out/qa/blackdetect.log" || true
"$FFMPEG" -hide_banner -i "$VIDEO" -vf "freezedetect=n=-50dB:d=2" -an -f null - 2> "$ROOT/out/qa/freezedetect.log" || true
"$FFMPEG" -hide_banner -i "$VIDEO" -af "ebur128=peak=true" -f null - 2> "$ROOT/out/qa/audio-loudness.log" || true
echo "--- SUMMARY ---"
cat "$ROOT/out/qa/summary.json"
echo "--- DECODE ERRORS ---"
cat "$ROOT/out/qa/decode-errors.log"
echo "--- BLACK DETECT ---"
grep -E "black_start|black_end" "$ROOT/out/qa/blackdetect.log" || echo "No black segments detected at threshold."
echo "--- FREEZE DETECT ---"
grep -E "freeze_start|freeze_end" "$ROOT/out/qa/freezedetect.log" || echo "No freeze segments detected."
echo "--- LOUDNESS ---"
grep -E "Integrated loudness|True peak|Loudness range" "$ROOT/out/qa/audio-loudness.log" | tail -12 || true
