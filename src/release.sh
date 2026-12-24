#!/bin/bash
# one release: build, check that every old save still loads, write docs/, test the site, commit and push to main, publish docs/ on the gh-pages branch. usage: ./release.sh 106 "這版改了什麼"
set -e; cd "$(dirname "$0")"; [ -n "$1" ] || { echo "usage: ./release.sh <version> <note>"; exit 1; }
echo "$1" > VERSION; python3 core.py; python3 build.py; python3 saves.py; if [ -n "$(git status --porcelain -- code.js)" ]; then python3 tcode.py make; else python3 tcode.py; fi; python3 tcard.py; python3 tclip.py; python3 ttouch.py; python3 tbar.py; python3 tweb.py; python3 web.py ../docs; rm -f game/_t.html
cd ..; git add -A; git commit -q -m "v$1 $2"; git push -q origin main; git push -q origin "$(git subtree split -q --prefix docs HEAD)":refs/heads/gh-pages; git log --oneline -1
