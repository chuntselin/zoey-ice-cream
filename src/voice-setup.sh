#!/bin/bash
# models for recording new lines (about 1.5 GB, not needed to change or build the game)
cd "$(dirname "$0")"; mkdir -p tts/zv/m tts/spkm; G=https://github.com; K=$G/k2-fsa/sherpa-onnx/releases/download
pip install -q --break-system-packages sherpa-onnx kokoro-onnx misaki pypinyin jieba speechmos onnxruntime opencc-python-reimplemented pyloudnorm soundfile scipy
curl -sL $K/tts-models/sherpa-onnx-zipvoice-distill-fp32-zh-en-emilia.tar.bz2 | tar xj -C tts/zv/m
curl -sL -o tts/zv/vocos_24khz.onnx $K/vocoder-models/vocos_24khz.onnx
curl -sL $K/asr-models/sherpa-onnx-sense-voice-zh-en-ja-ko-yue-2024-07-17.tar.bz2 | tar xj -C tts
curl -sL -o tts/spkm/campplus.onnx $K/speaker-recongition-models/3dspeaker_speech_campplus_sv_zh-cn_16k-common.onnx
for f in kokoro-v1.0.onnx voices-v1.0.bin; do curl -sL -o tts/$f $G/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/$f; done; ls tts
