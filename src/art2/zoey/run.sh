#!/bin/bash
# Zoey as a 3D model, painted in the picture-book style. needs: python3 with numpy, opencv, cairocffi, pillow; gcc; Noto Sans CJK
# ./run.sh try            one figure, small and quick          -> /tmp/art/zoey/b.png
# ./run.sh turn           all sides and six faces (5 minutes)  -> /tmp/art/小羽-轉一圈與表情.jpg
# ./run.sh scene          with the bear; run ../bear/run.sh first (3 minutes) -> /tmp/art/小羽和台灣黑熊.jpg
# ./run.sh cmp            beside the book; the book's pictures are private and not in this repo (/tmp/zo/r_p02.png, r_cover.png)
set -e; D="$(cd "$(dirname "$0")" && pwd)"; mkdir -p /tmp/art/lib /tmp/art/zoey
[ "$D" = /tmp/art/zoey ] || { cp "$D"/*.py "$D"/zoey.c /tmp/art/zoey/; cp "$D"/../lib/* /tmp/art/lib/; }
gcc -O3 -march=native -ffast-math -shared -fPIC -o /tmp/art/lib/libstrokes.so /tmp/art/lib/strokes.c -lm
cd /tmp/art/zoey; gcc -Ofast -march=native -fopenmp -shared -fPIC -o libzoey.so zoey.c -lm
case "${1:-try}" in try) python3 pose.py;; turn) python3 sheets.py turn 2;; cmp) python3 sheets.py cmp 2;; scene) python3 scene.py 2;; esac
