#!/bin/sh
set -eu
cd "$(dirname "$0")"
python3 prepare.py
cargo build --release
python3 run.py ./target/release/speechpilot
sha256sum -c SHA256SUMS
