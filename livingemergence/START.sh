#!/usr/bin/env bash
# livingemergence launcher. The stick is exFAT (no exec bits, no symlinks): always run it as `bash START.sh <cmd>`.
#   check          tools + asset checksums
#   omni-up        install + start API-OMNI-BRAIN (daemon, 127.0.0.1:$LE_OMNI_PORT)
#   mgd-build      build the Machine God VM image into $LE_RUN/mgd (offline, from assets/)
#   mgd-up         start the VM and open the Machine God window
#   up             omni-up + (build if needed) + mgd-up
#   down | status
# Env: LE_RUN (default ~/livingemergence-run), LE_OMNI_PORT (8799), MGD_GUI_PORT (8861).
set -euo pipefail
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"
RUN="${LE_RUN:-$HOME/livingemergence-run}"
OMNI_PORT="${LE_OMNI_PORT:-8799}"; GUI_PORT="${MGD_GUI_PORT:-8861}"
export OMNIPOOL_HOME="$RUN/omnipool" OMNIPOOL_STATE="$RUN/omnipool-state"
export MGD_HOME="$RUN/mgd" MGD_ASSETS="$ROOT/assets/from-vps" MGD_OMNI_PORT="$OMNI_PORT" MGD_GUI_PORT="$GUI_PORT"
PYZ="$RUN/bin/API-OMNI-BRAIN.pyz"; APP="$RUN/app"; PIDF="$RUN/omnipool.pid"

omni_ok() { curl -sf -m 3 -H 'X-Omnipool: 1' -o /dev/null "http://127.0.0.1:$OMNI_PORT/"; }

cmd_check() {
  local rc=0 t
  for t in python3 curl qemu-system-x86_64 qemu-img debugfs dpkg-deb e2fsck resize2fs; do
    command -v "$t" >/dev/null && echo "ok   $t" || { echo "MISS $t"; rc=1; }
  done
  [ -w /dev/kvm ] && echo "ok   /dev/kvm" || { echo "MISS /dev/kvm (rw)"; rc=1; }
  command -v google-chrome >/dev/null || command -v chromium >/dev/null || echo "warn no chrome/chromium (window only)"
  ( cd "$ROOT" && sha256sum -c --quiet ASSETS.sha256 ) && echo "ok   assets sha256" || { echo "FAIL assets sha256"; rc=1; }
  ( cd "$ROOT/api-omni-brain/bin" && sha256sum -c --quiet SHA256SUMS ) && echo "ok   omni pyz sha256" || { echo "FAIL omni pyz"; rc=1; }
  return $rc
}

cmd_omni_up() {
  omni_ok && { echo "omnibrain already up on :$OMNI_PORT"; return 0; }
  mkdir -p "$RUN/bin" "$OMNIPOOL_HOME" "$OMNIPOOL_STATE"; chmod 700 "$OMNIPOOL_HOME"
  cp "$ROOT/api-omni-brain/bin/API-OMNI-BRAIN.pyz" "$PYZ"; chmod +x "$PYZ"
  [ -f "$OMNIPOOL_HOME/settings.json" ] || python3 -c 'import json,sys;print(json.dumps({"port":int(sys.argv[1])}))' "$OMNI_PORT" >"$OMNIPOOL_HOME/settings.json"
  chmod 600 "$OMNIPOOL_HOME/settings.json"
  [ -f "$OMNIPOOL_HOME/keys.env" ] || { : >"$OMNIPOOL_HOME/keys.env"; chmod 600 "$OMNIPOOL_HOME/keys.env"; }
  for f in providers_free.json switchyard.json; do [ -f "$OMNIPOOL_HOME/$f" ] || cp "$ROOT/api-omni-brain/config/$f" "$OMNIPOOL_HOME/$f"; done
  setsid nohup python3 "$PYZ" --daemon >"$RUN/omnipool.log" 2>&1 & echo $! >"$PIDF"
  for _ in $(seq 1 30); do omni_ok && { echo "omnibrain up on :$OMNI_PORT (keys: $OMNIPOOL_HOME/keys.env)"; return 0; }; sleep 1; done
  tail -5 "$RUN/omnipool.log" >&2; echo "omnibrain not up in 30 s" >&2; return 1
}

derive_vm_key() {  # the VM key = the omnipool's "openai" app key, derived from its app_key; never printed
  mkdir -p "$MGD_HOME/secret"; chmod 700 "$MGD_HOME/secret"
  python3 -I - "$OMNIPOOL_HOME/settings.json" "$MGD_HOME/secret/omni.key" <<'PY'
import hmac, hashlib, json, os, sys
ak = json.load(open(sys.argv[1]))["app_key"]
k = "op-openai-" + hmac.new(ak.encode(), b"openai", hashlib.sha256).hexdigest()[:24]
fd = os.open(sys.argv[2], os.O_WRONLY | os.O_CREAT | os.O_TRUNC, 0o600)
os.write(fd, k.encode()); os.close(fd)
PY
}

app_sync() {  # run the app from a normal filesystem: exec bits + symlinks work there
  mkdir -p "$APP"; rsync -rt --delete "$ROOT/machine-god-desktop/" "$APP/"
  find "$APP/bin" "$APP/image" "$APP/sync" -type f -exec chmod +x {} +
}

cmd_mgd_build() {
  cmd_omni_up; derive_vm_key; app_sync
  mkdir -p "$MGD_HOME"; [ -d "$MGD_HOME/debs-cache" ] || cp -r "$ROOT/assets/mgd-cache/debs-cache" "$MGD_HOME/debs-cache"
  bash "$APP/bin/mgd" build
}

cmd_mgd_up() {
  cmd_omni_up; derive_vm_key; app_sync
  [ -f "$MGD_HOME/eos/rootfs-mgd.img" ] || cmd_mgd_build
  bash "$APP/bin/mgd" open
}

cmd_down() {
  [ -x "$APP/bin/mgd" ] && bash "$APP/bin/mgd" down || true
  [ -s "$PIDF" ] && kill "$(cat "$PIDF")" 2>/dev/null || true; rm -f "$PIDF"
}

cmd_status() {
  omni_ok && echo "omnibrain: up :$OMNI_PORT" || echo "omnibrain: down"
  [ -x "$APP/bin/mgd" ] && echo "mgd: $(bash "$APP/bin/mgd" status | head -1)" || echo "mgd: not installed"
}

case "${1:-}" in
  check) cmd_check ;; omni-up) cmd_omni_up ;; mgd-build) cmd_mgd_build ;; mgd-up) cmd_mgd_up ;;
  up) cmd_mgd_up ;; down) cmd_down ;; status) cmd_status ;;
  *) sed -n 2,10p "${BASH_SOURCE[0]}"; exit 1 ;;
esac
