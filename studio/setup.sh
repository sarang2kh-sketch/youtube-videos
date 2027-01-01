#!/bin/bash
# Installs everything the studio scripts need into ~/.studio (safe to run again).
set -e
mkdir -p ~/.studio/fonts ~/.studio/dl; cd ~/.studio/dl
R=https://github.com/k2-fsa/sherpa-onnx/releases/download
get(){ [ -f ../$1/.ok ] && return; mkdir -p ../$1; curl -sSfL --retry 3 "$2" | tar xj --strip-components=1 -C ../$1; touch ../$1/.ok; }
get st $R/tts-models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11.tar.bz2 & a=$!
get sv $R/asr-models/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-int8-2024-07-17.tar.bz2 & b=$!
pip install -q --break-system-packages numpy pillow soundfile sherpa-onnx skia-python 2>/dev/null || pip install -q numpy pillow soundfile sherpa-onnx skia-python & c=$!
if [ ! -f ../fonts/Pretendard-Black.otf ]; then npm pack pretendard@1.3.9 >/dev/null 2>&1; tar xzf pretendard-1.3.9.tgz; cp package/dist/public/static/Pretendard-{Medium,Bold,Black}.otf ../fonts/; fi
wait $a; wait $b; wait $c
dpkg -s libegl1 libgles2 ffmpeg >/dev/null 2>&1 || { (apt-get update -q; apt-get install -y -q libegl1 libgl1 libgles2 ffmpeg) >/dev/null 2>&1; }
rm -rf ~/.studio/dl; python3 -c "import skia,sherpa_onnx"; ffmpeg -version | head -1; echo ready
