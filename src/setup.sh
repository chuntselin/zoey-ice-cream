#!/bin/bash
# prepare a fresh clone for work: working copy of the site files and the recordings, taken from docs/
cd "$(dirname "$0")"; mkdir -p game data shots; cp ../docs/art.js ../docs/gown.js ../docs/doc.js game/; python3 unsplit.py; pip install -q --break-system-packages playwright 2>/dev/null; python3 core.py && python3 build.py
