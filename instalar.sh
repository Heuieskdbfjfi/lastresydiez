#!/bin/bash
# Prepara un espacio nuevo. Uso: bash instalar.sh   (tarda unos minutos la primera vez)
set -e; R="$(cd "$(dirname "$0")" && pwd)"
[ -e /home/claude/canal ] || { mkdir -p /home/claude; ln -s "$R" /home/claude/canal; }
pip install --break-system-packages -q sherpa-onnx soundfile scipy librosa opencv-python-headless pillow playwright numpy cairocffi 2>&1 | tail -1
cd /home/claude/canal; mkdir -p voces/whisper voces/wsm voces/st3
[ -f voces/st3/voice.bin ] || curl -sL https://github.com/k2-fsa/sherpa-onnx/releases/download/tts-models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11.tar.bz2 | tar xj -C voces/st3 --strip-components=1
U=https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models
[ -f voces/whisper/base-encoder.onnx ] || { curl -sL $U/sherpa-onnx-whisper-base.tar.bz2 | tar xj -C voces/whisper --strip-components=1 --wildcards '*base-encoder.onnx' '*base-decoder.onnx' '*base-tokens.txt'; }
[ -f voces/wsm/small-encoder.int8.onnx ] || { curl -sL $U/sherpa-onnx-whisper-small.tar.bz2 | tar xj -C voces/wsm --strip-components=1 --wildcards '*small-encoder.int8.onnx' '*small-decoder.int8.onnx' '*small-tokens.txt'; }
command -v google-chrome >/dev/null || python3 -m playwright install chromium
mkdir -p ~/.fonts; cp kit/fuentes/*.ttf ~/.fonts/; fc-cache -f
fc-list | grep -qi montserrat || echo "AVISO: falta la tipografía Montserrat (instalar desde el repositorio google/fonts de GitHub)"
command -v ffmpeg >/dev/null || echo "AVISO: falta ffmpeg"
python3 -c "import sys;sys.path.insert(0,'kit');import voces;print('voces listas:',list(voces.VOCES))"
echo "Para crear imágenes 3D nuevas: pip install --break-system-packages bpy"
