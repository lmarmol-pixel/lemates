# Render en Windows. Uso: .\scripts\render.ps1 Albanil albanil
param($Id, $Nombre)
npx remotion render src/index.ts $Id "out/$Nombre-raw.mp4" --codec h264 --crf 18 --gl=angle --concurrency=1
ffmpeg -y -i "out/$Nombre-raw.mp4" -c:v copy -af "loudnorm=I=-14:TP=-1.5:LRA=11" -c:a aac -b:a 192k -ar 48000 -movflags +faststart "out/LeMa-$Nombre.mp4"
