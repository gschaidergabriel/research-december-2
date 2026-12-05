#!/usr/bin/env bash
set -euo pipefail
cd -- "$(dirname -- "$0")"
mkdir -p private
python3 -m venv private/venv
private/venv/bin/pip install -r requirements.txt
python3 - <<'PY'
import urllib.request,pathlib,hashlib
p=pathlib.Path('private');rev='41fb90aa991fc17c903b7db72a450c297130811d'
for f in ['base_e961.onnx','base_e961.onnx.json']:
 target=p/f
 if not target.exists(): urllib.request.urlretrieve(f'https://huggingface.co/Thorsten-Voice/Piper-Base/resolve/{rev}/onnx/{f}',target)
assert hashlib.sha256((p/'base_e961.onnx').read_bytes()).hexdigest()=='ea01b491b411c3a4849fc381f515644e461561c0997db03b685faf952392dd4f'
PY
private/venv/bin/python benchmark.py
