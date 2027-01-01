#!/bin/bash
# Downloads fonts and models, then prepares the audio. Put the original video at edit/src.mov first.
# Needs: ffmpeg, python packages in ../requirements.txt, node + playwright (chromium), libegl1, libgles2
set -e
cd "$(dirname "$0")"; mkdir -p dl fonts asr
curl -fsSL -o dl/bd.rnnn https://raw.githubusercontent.com/GregorR/rnnoise-models/master/beguiling-drafter-2018-08-30/bd.rnnn
curl -fsSL -o dl/selfie.tflite https://storage.googleapis.com/mediapipe-models/image_segmenter/selfie_segmenter/float16/latest/selfie_segmenter.tflite
curl -fsSL -o vad.onnx https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/silero_vad.onnx
for w in SemiBold Bold ExtraBold Black; do curl -fsSL -o fonts/Poppins-$w.ttf https://raw.githubusercontent.com/google/fonts/main/ofl/poppins/Poppins-$w.ttf; done
ffmpeg -v error -y -i src.mov -map 0:a:0 -ac 1 -ar 16000 a16.wav
ffmpeg -v error -y -i src.mov -map 0:a:0 -ac 1 -ar 48000 a48.wav
ffmpeg -v error -y -i a48.wav -af "highpass=f=75,arnndn=m=dl/bd.rnnn:mix=0.92" dn.wav
# Only for transcribing a new video (about 540 MB):
# curl -fsSL https://github.com/k2-fsa/sherpa-onnx/releases/download/asr-models/sherpa-onnx-whisper-turbo.tar.bz2 | tar xj -C asr
