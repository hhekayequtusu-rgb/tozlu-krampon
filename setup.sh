#!/bin/bash
# Fetches everything that is too big for the project: voices, fonts, instruments, map data.
set -e; cd "$(dirname "$0")"
python3 -m pip install -q --break-system-packages numpy scipy soundfile opencv-python-headless cairocffi sherpa-onnx uharfbuzz fonttools brotli 2>&1 | grep -v WARNING || true
python3 -m pip install -q --break-system-packages --no-deps tinysoundfont 2>&1 | grep -v WARNING || true
mkdir -p fonts sf npm tts/supertonic tts/whisper
R=https://github.com/k2-fsa/sherpa-onnx/releases/download
[ -f tts/supertonic/voice.bin ] || { curl -sSLf -o /tmp/v.tbz $R/tts-models/sherpa-onnx-supertonic-3-tts-int8-2026-05-11.tar.bz2; tar xjf /tmp/v.tbz -C tts/supertonic --strip-components=1; }
[ -f tts/whisper/small-tokens.txt ] || { curl -sSLf -o /tmp/w.tbz $R/asr-models/sherpa-onnx-whisper-small.tar.bz2; tar xjf /tmp/w.tbz -C tts/whisper --strip-components=1 --wildcards '*small-decoder.int8.onnx' '*small-encoder.int8.onnx' '*small-tokens.txt'; }
G=https://raw.githubusercontent.com/google/fonts/main/ofl
[ -f fonts/Jost_wght.ttf ] || curl -sSLf -o fonts/Jost_wght.ttf "$G/jost/Jost%5Bwght%5D.ttf"
[ -f fonts/LeagueGothic_wdth.ttf ] || curl -sSLf -o fonts/LeagueGothic_wdth.ttf "$G/leaguegothic/LeagueGothic%5Bwdth%5D.ttf"
[ -f sf/gu.sf2 ] || curl -sSLf -o sf/gu.sf2 https://raw.githubusercontent.com/mrbumpy409/GeneralUser-GS/main/GeneralUser-GS.sf2
[ -d npm/wa ] || { (cd npm && npm pack world-atlas@2 --silent >/dev/null && mkdir wa && tar xzf world-atlas-2*.tgz -C wa); }
# Naturalness rater for the voice takes. Optional: without it tts.py still works.
( mkdir -p tts/mos; python3 -c "import torch,torchaudio" 2>/dev/null || python3 -m pip install -q --break-system-packages torch torchaudio
  [ -d tts/mos/code ] || git clone -q --depth 1 https://github.com/tarepan/SpeechMOS tts/mos/code
  [ -f tts/mos/utmos.pt ] || { curl -sSLf -o tts/mos/u.tmp https://github.com/tarepan/SpeechMOS/releases/download/v1.0.0/utmos22_strong_step7459_v1.pt && mv tts/mos/u.tmp tts/mos/utmos.pt; } ) || echo "no naturalness rater, going on without it"
echo hazır
