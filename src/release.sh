#!/bin/bash
# one release: build, check that every old save still loads, write docs/, test the site, commit, tag, push. usage: ./release.sh 106 "這版改了什麼"
set -e; cd "$(dirname "$0")"; [ -n "$1" ] || { echo "usage: ./release.sh <version> <note>"; exit 1; }
echo "$1" > VERSION; python3 core.py; python3 build.py; python3 saves.py; python3 tweb.py; python3 web.py ../docs; rm -f game/_t.html
cd ..; git add -A; git commit -q -m "v$1 $2"; git tag -a "v$1" -m "$2"; git push -q origin main "v$1"; git log --oneline -1
