#!/bin/bash
set -e
cd "$(dirname "$0")/.."
.workflow-venv/bin/python tools/animatic.py segments
binaries/ffmpeg -y -loglevel error -f concat -safe 0 -i workflow/07-segments/concat.txt -c copy workflow/08-rough/visual-10fps.mp4
binaries/ffmpeg -y -loglevel error -threads 2 -i workflow/08-rough/visual-10fps.mp4 -i source/original.mp4 -filter_complex_script workflow/08-rough/overlay-filter.txt -map "[out]" -map 1:a:0 -t 421.628005 -c:v libx264 -threads 2 -preset fast -crf 19 -pix_fmt yuv420p -c:a copy -movflags +faststart workflow/08-rough/harness-full-animatic-r01.mp4
binaries/ffprobe -v error -show_entries format=duration,size:stream=codec_name,width,height,avg_frame_rate,nb_frames,sample_rate,channels -of json workflow/08-rough/harness-full-animatic-r01.mp4 > workflow/08-rough/probe.json
binaries/ffmpeg -v error -threads 2 -i workflow/08-rough/harness-full-animatic-r01.mp4 -f null -
echo "FULL ROUGH DECODE PASSED"
binaries/ffmpeg -y -loglevel error -threads 2 -i workflow/08-rough/harness-full-animatic-r01.mp4 -vf "fps=1/10,scale=240:135,tile=6x8:padding=4:margin=4" -frames:v 1 -update 1 workflow/08-rough/contact.jpg
cat workflow/08-rough/probe.json
