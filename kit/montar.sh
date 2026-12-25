#!/bin/bash
# bash kit/montar.sh <carpeta del vídeo> <salida.mp4>  -> voces, sonido, imagen (en dos mitades a la vez) y unión
set -e; export PYTHONPATH=/home/claude/canal/kit; cd "$1"; S=$SECONDS
python3 vo3.py 2>/dev/null | grep -E "^[a-z0-9]+ [0-9]+ "; echo "voces $((SECONDS-S)) s"
python3 aud.py
ffmpeg -y -loglevel error -i mix.wav -af "acompressor=threshold=-20dB:ratio=2.2:attack=8:release=160,loudnorm=I=-14:TP=-1.5:LRA=11" -ar 48000 -c:a aac -b:a 192k a.m4a
python3 comp.py parte 0 .5 h1 & A=$!; python3 comp.py parte .5 1 h2; wait $A
printf "file h1.mp4\nfile h2.mp4\n" > l.txt
ffmpeg -y -loglevel error -f concat -safe 0 -i l.txt -i a.m4a -map 0:v -map 1:a -c copy -shortest -movflags +faststart "$2"
echo "TOTAL $((SECONDS-S)) s"
