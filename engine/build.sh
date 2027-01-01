#!/bin/bash
# [FMT=45|IG] build.sh VIDEO_DIR OUT.mp4 [JOBS]  -- full render of one video (FMT=45: 1080x1350, FMT=IG: 9:16 Instagram layout)
set -e
E=$(cd "$(dirname "$0")"; pwd); J=${3:-4}; PY=${PY:-python3}; OUT=$(realpath -m "$2"); cd "$1"
export PYTHONPATH=$E NODE_PATH=${NODE_PATH:-$(npm root -g)}
$PY $E/plan.py; $PY $E/kit.py; $PY $E/audio.py; $PY $E/mix.py; rm -rf ov v[0-9].mp4
p=""; for k in $(seq 0 $((J-1))); do $PY $E/render.py $k $J > r$k.log 2>&1 & p="$p $!"; done; for q in $p; do wait $q || true; done
grep -L DONE r[0-9].log | grep . && { echo RENDER FAILED; exit 1; }
p=""; for k in $(seq 0 $((J-1))); do node $E/shot.js ov part $k $J & p="$p $!"; done; for q in $p; do wait $q; done
bash $E/finish.sh "$OUT"; rm -rf ov v.mp4 v[0-9].mp4; echo "BUILT $OUT"
