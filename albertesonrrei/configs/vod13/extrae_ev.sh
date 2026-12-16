#!/bin/bash
# feed (arriba dcha) y zona de acciones (centro-arriba) a 2 fps
g=$1; D=/tmp/claude-0/s/305599892752/scratchpad/vod13; mkdir -p $D/ev/$g
ffmpeg -v error -y -i $D/${g}_*.mkv -filter_complex "fps=2,split=2[a][b];[a]crop=560:300:1360:10[f];[b]crop=900:200:510:110,format=gray[c]" -map "[f]" $D/ev/$g/f_%05d.png -map "[c]" $D/ev/$g/c_%05d.png
echo $g hecho
