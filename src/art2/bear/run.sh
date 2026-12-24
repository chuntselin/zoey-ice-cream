#!/bin/bash
# the Taiwan black bear in four styles, all from one model. needs: python3 with numpy, opencv, cairocffi, pillow; gcc; Noto Sans CJK.
# results in /tmp/art: 台灣黑熊-四種風格.jpg, and with zoey.npy from ../run.sh also 台灣黑熊-站在小羽旁邊.jpg (about 12 minutes on two cores)
# one style, small and quick: ./run.sh try film|plush|book|paper  -> /tmp/art/bear/<style>.png
set -e; D="$(cd "$(dirname "$0")" && pwd)"; mkdir -p /tmp/art/lib /tmp/art/bear
[ "$D" = /tmp/art/bear ] || { cp "$D"/*.py "$D"/bear.c /tmp/art/bear/; cp "$D"/../lib/* /tmp/art/lib/; }
gcc -O3 -march=native -ffast-math -shared -fPIC -o /tmp/art/lib/libstrokes.so /tmp/art/lib/strokes.c -lm
cd /tmp/art/bear; gcc -Ofast -march=native -fopenmp -shared -fPIC -o libbear.so bear.c -lm
if [ "$1" = try ]; then python3 "$2.py"; exit; fi
for s in film plush book paper; do python3 $s.py full; done
python3 sheet4.py; [ -f /tmp/art/zoey.npy ] && python3 beside.py || true
