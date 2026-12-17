#!/usr/bin/env bash
# Render en Linux (nube). Uso: scripts/render.sh Albanil albanil [audio.mp3]
set -e
ID=$1; NOMBRE=$2
npx remotion render src/index.ts "$ID" "out/$NOMBRE-raw.mp4" --codec h264 --crf 18 --browser-executable=/opt/pw-browsers/chromium --gl=angle --concurrency=1
if [ -n "$3" ]; then
  ffmpeg -y -i "out/$NOMBRE-raw.mp4" -i "$3" -map 0:v -map 1:a -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11" -c:a aac -b:a 192k -ar 48000 -movflags +faststart "out/LeMa-$NOMBRE.mp4"
else
  ffmpeg -y -i "out/$NOMBRE-raw.mp4" -c:v copy -an -movflags +faststart "out/LeMa-$NOMBRE.mp4"
fi
