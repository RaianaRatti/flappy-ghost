#!/usr/bin/env bash
# Builds the browser (WebAssembly) version of the game into dist/ using pygbag.
# Only the game files are staged so local folders like .venv aren't bundled.
set -euo pipefail

cd "$(dirname "$0")"

STAGE=".build/flappy-ghost"
rm -rf .build dist
mkdir -p "$STAGE"
cp main.py config.py "$STAGE/"
cp -R images "$STAGE/"

PYTHON="$(command -v python3 || command -v python)"
"$PYTHON" -m pip install --quiet "pygbag==0.9.3"
"$PYTHON" -m pygbag --build --title "Flappy Ghost" "$STAGE"

cp -R "$STAGE/build/web" dist
