#!/bin/bash
# bash kit/subir.sh <id> [más ids]  -> deja vídeo y miniatura en la rama «subidas» y escribe sus enlaces
# Quita de esa rama los que publicados.json marque como "publicado".
set -e; cd /home/claude/canal; R=$(git remote get-url origin); T=$(mktemp -d)
git clone -q --depth 1 --branch subidas "$R" $T/s 2>/dev/null || { git init -q $T/s; git -C $T/s remote add origin "$R"; }
cd $T/s; python3 - <<'P'
import json,os
for p in json.load(open("/home/claude/canal/datos/publicados.json")):
    if p.get("estado")=="publicado":
        for e in(".mp4",".jpg"):
            if os.path.exists(p["id"]+e):os.remove(p["id"]+e)
P
for i in "$@"; do if [ -d /home/claude/canal/largos/$i ]; then cp /home/claude/canal/largos/$i/subida.mp4 $i.mp4; cp /home/claude/canal/largos/$i/miniatura.jpg $i.jpg; else cp /home/claude/canal/historias/$i/video.mp4 $i.mp4; cp /home/claude/canal/historias/$i/miniatura.jpg $i.jpg; fi; done
git checkout -q --orphan nueva; git add -A; git -c user.name="${GIT_AUTHOR_NAME:-Claude}" -c user.email="${GIT_AUTHOR_EMAIL:-noreply@anthropic.com}" commit -qm "Vídeos pendientes"; git push -qf origin nueva:subidas
B=$(echo "$R" | sed -E 's#.*github.com[:/]##; s#\.git$##')
for i in "$@"; do for e in mp4 jpg; do echo "https://raw.githubusercontent.com/$B/subidas/$i.$e"; done; done
