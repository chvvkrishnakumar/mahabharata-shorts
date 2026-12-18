#!/usr/bin/env bash
set -euo pipefail
test "$(uname -m)" = x86_64
if ! command -v fc-match >/dev/null || ! dpkg -s libcairo2 >/dev/null || ! fc-list | grep -i 'Liberation Serif' >/dev/null; then
  sudo apt-get update -qq
  sudo apt-get install -y --no-install-recommends libcairo2 fontconfig fonts-liberation
fi
python -m pip install -r .engine/requirements.txt imageio-ffmpeg
touch 'Daily Story.txt'
dest="$PWD/.voice"
mkdir -p "$dest"
cd "$RUNNER_TEMP"
curl --proto '=https' --proto-redir '=https' --retry 3 -fsSL "$VOICE_MODEL_URL" -o voice.tar.gz
echo '68cae573629a1fdd1bb4ba7afcda814504463be181beacec4b4f648f81c35b40  voice.tar.gz' | sha256sum -c -
tar -xzf voice.tar.gz -C "$dest"
runtime=sherpa-onnx-v2.0.4-linux-x64-shared
curl --proto '=https' --proto-redir '=https' --retry 3 -fsSL "https://github.com/k2-fsa/sherpa-onnx/releases/download/v2.0.4/$runtime.tar.bz2" -o runtime.tar.bz2
echo '941e4d2617bd6cc7a57c0b5db13d1066cecaf1972c500e885bbfd754d441f4d0  runtime.tar.bz2' | sha256sum -c -
mkdir -p "$dest/linux"
tar -xjf runtime.tar.bz2 --strip-components=1 -C "$dest/linux" "$runtime/lib" "$runtime/bin/sherpa-onnx-offline-tts"
chmod +x "$dest/linux/bin/sherpa-onnx-offline-tts"
echo "LD_LIBRARY_PATH=$dest/linux/lib:${LD_LIBRARY_PATH:-/usr/lib}" >> "$GITHUB_ENV"
echo "SERIES_SERIF=$(fc-match -f '%{file}' 'Liberation Serif:style=Bold')" >> "$GITHUB_ENV"
echo "SERIES_SANS=$(fc-match -f '%{file}' 'Liberation Sans:style=Bold')" >> "$GITHUB_ENV"
