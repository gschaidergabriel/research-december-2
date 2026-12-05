#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 prepare.py
cargo build --release
./target/release/speechpilot
./target/release/speechpilot synth model.f64le heldout.features reload.wav
cmp reload.wav synthesis.wav
sha256sum -c SHA256SUMS
