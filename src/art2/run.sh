#!/bin/bash
# paints the refined picture of the ball from the game's own data. needs: python3 with numpy, opencv, cairocffi, playwright; gcc. result: /tmp/art/after.png (about 6 minutes)
set -e; D="$(cd "$(dirname "$0")" && pwd)"; G="${1:-$D/../game}"; mkdir -p /tmp/art/lib /tmp/art/src /tmp/art/game
[ "$D" = /tmp/art ] || { cp "$D"/*.py /tmp/art/; cp "$D"/lib/* /tmp/art/lib/; }
gcc -O3 -march=native -ffast-math -shared -fPIC -o /tmp/art/lib/libstrokes.so /tmp/art/lib/strokes.c -lm
cp "$G"/*.js "$G"/index.html /tmp/art/game/; cd /tmp/art; python3 unpack.py
python3 -m http.server 8188 -d /tmp/art/game >/dev/null 2>&1 & S=$!; trap "kill $S" EXIT; sleep 1
python3 cap.py; python3 mkbeasts.py; python3 crown.py; python3 gown.py 3; python3 zoey.py; python3 room.py; python3 final.py; python3 now.py
