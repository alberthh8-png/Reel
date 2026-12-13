#!/bin/bash
# Uso: analizar.sh VIDEO NOMBRE  -> deja en scratchpad/vod13/NOMBRE/: info, mosaicos (1 cada 4 s, 5x5 con la hora) y audio por pistas
set -e
V="$1"; N="$2"
D=/tmp/claude-0/s/305599892752/scratchpad/vod13/$N
mkdir -p "$D/mos"
ffprobe -v error -show_entries format=duration:stream=index,codec_type,width,height,r_frame_rate,channels -of compact "$V" > "$D/info.txt"
# volumen medio de cada pista de audio (primeros 10 min) para ver cuáles suenan
for a in $(ffprobe -v error -select_streams a -show_entries stream=index -of csv=p=0 "$V"); do
  echo -n "pista $a: " >> "$D/info.txt"
  ffmpeg -v info -t 600 -i "$V" -map 0:$a -af volumedetect -f null - 2>&1 | grep -E "mean_volume|max_volume" | tr '\n' ' ' >> "$D/info.txt"; echo >> "$D/info.txt"
done
# mosaicos: 1 fotograma cada 4 s, 25 por imagen (100 s por mosaico)
ffmpeg -v error -y -i "$V" -vf "fps=1/4,scale=384:-2,drawtext=text='%{pts\:hms}':x=6:y=6:fontsize=26:fontcolor=yellow:box=1:boxcolor=black@0.6,tile=5x5" -an "$D/mos/m_%03d.jpg"
# audio de la pista 1 en mp3 mono para Scribe / volumen
ffmpeg -v error -y -i "$V" -map 0:a:0 -ac 1 -ar 16000 -b:a 64k "$D/audio1.mp3"
echo hecho
