#!/usr/bin/env bash
# Mezcla final de audio y codificación del video (preferencias de Lewys incluidas).
# Uso: ./mezcla.sh voz.wav music.wav sfx.wav DURACION_SEGUNDOS carpeta_frames salida.mp4
#   voz.wav   : narración ya acelerada (atempo=1.15), 48 kHz
#   music.wav : música generada por sfx_base.py (va a 14 % y baja sola cuando hay voz)
#   sfx.wav   : efectos generados por sfx_base.py (bajan solos cuando hay voz)
set -euo pipefail
VOZ=$1; MUS=$2; SFX=$3; DUR=$4; FRAMES=$5; OUT=$6
ffmpeg -y -hide_banner -loglevel error -i "$VOZ" -i "$MUS" -i "$SFX" -filter_complex \
"[0:a]aresample=48000,apad=whole_dur=${DUR},asplit=3[v][vk1][vk2];\
[1:a]volume=0.14[m];[m][vk1]sidechaincompress=threshold=0.02:ratio=8:attack=15:release=350[md];\
[2:a]volume=0.9[s];[s][vk2]sidechaincompress=threshold=0.015:ratio=10:attack=5:release=250[sd];\
[v][md][sd]amix=inputs=3:normalize=0:duration=first,loudnorm=I=-14:TP=-1.5:LRA=11[out]" \
-map "[out]" -ar 48000 -ac 2 -t "$DUR" mix.wav
ffmpeg -y -hide_banner -loglevel error -framerate 30 -i "$FRAMES/f_%05d.jpg" -i mix.wav \
  -c:v libx264 -preset slow -crf 18 -pix_fmt yuv420p -movflags +faststart -c:a aac -b:a 192k -shortest "$OUT"
