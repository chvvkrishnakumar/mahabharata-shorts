#!/usr/bin/env bash
set -euo pipefail
test "$(uname -m)" = x86_64
if ! command -v fc-match >/dev/null || ! dpkg -s libcairo2 >/dev/null || ! fc-list | grep -i 'Liberation Serif' >/dev/null; then
  sudo apt-get update -qq
  sudo apt-get install -y --no-install-recommends libcairo2 fontconfig fonts-liberation
fi
python -m pip install -r .engine/requirements.txt imageio-ffmpeg
touch 'Daily Story.txt'
python -B .engine/get_telugu.py
echo "SERIES_SERIF=$(fc-match -f '%{file}' 'Liberation Serif:style=Bold')" >> "$GITHUB_ENV"
echo "SERIES_SANS=$(fc-match -f '%{file}' 'Liberation Sans:style=Bold')" >> "$GITHUB_ENV"
