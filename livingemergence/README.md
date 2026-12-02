# livingemergence

Machine God Desktop (EntityOS VM with the Machine God harness) plus API-OMNI-BRAIN (free-model router), runnable from this stick.
Snapshot of 2026-11-30 from Immortal's laptop. The stick is exFAT: run everything as `bash START.sh <cmd>`.

## Run

```bash
bash START.sh check      # tools (qemu, KVM, debugfs, dpkg-deb, python3) + sha256 of every asset
bash START.sh up         # API-OMNI-BRAIN + build the VM on first use (about 2.5 min) + open the Machine God window
bash START.sh status
bash START.sh down
```

State lives in `~/livingemergence-run` (`LE_RUN`), never on the stick. Ports: omni brain 8799 (`LE_OMNI_PORT`), GUI 8861 (`MGD_GUI_PORT`).
Needs Linux x86_64 with `/dev/kvm`, `qemu-system-x86_64`, `qemu-img`, `debugfs`, `dpkg-deb`, `rsync`, `curl`, Python 3.8+, Chrome/Chromium for the window.

## What is inside

| Path | What |
|---|---|
| `api-omni-brain/` | Source, docs, `bin/API-OMNI-BRAIN.pyz` (the running build, sha256 in `bin/SHA256SUMS`), `config/` (provider list, switchyard, systemd units), `extras/` (optional `obscura`, `grok2api` binaries) |
| `machine-god-desktop/` | `entityos-mgd` at commit `fbdb5f9`: launcher `bin/mgd`, image build, guest services, tests. Spec in `SPEC.md` |
| `machine-god-loop/` | The Machine God self-improvement loop (propose, gated trial, ledger). Needs the laptop's `unified.db`, so it does not run from the stick alone |
| `assets/from-vps/` | EntityOS kernel, initrd, 1 GiB rootfs, `machine-god 0.1.2` harness and the bundled agent CLI |
| `assets/mgd-cache/` | `.deb` files and package index so the image builds offline |
| `ASSETS.sha256` | Checksums of everything under `assets/` and `api-omni-brain/extras/` |

`assets/` and `extras/` are git-ignored (large binaries); `ASSETS.sha256` guards them.

## Not included, on purpose

- No API keys. Put your own free-tier keys as `NAME=value` lines into `~/livingemergence-run/omnipool/keys.env` (mode 600) or add them in the omni brain web UI.
- No VM key: `START.sh` derives it from the new omnipool's own app key at start.
- No VM data disks, no browser profile, no laptop memory/unified.db. `bash START.sh mgd-build` snapshots the **local** `~/.claude` configuration of the machine it runs on into the VM (hooks, skills, CLAUDE.md, memory; secret files are dropped by `mgd-sync`).

## Verified here (2026-11-30)

`check` ok; omni brain started from the stick on an alternate port; VM built offline from the stick's assets (`IMAGE_BUILT`, `BRAIN_DB_OK`), booted with KVM, `/health` returned `omnibrain: true`, host `selftest` reported the omni brain reachable.
Not verified: a real model answer (the test pool had no provider keys), the Chrome window, a run on another machine.

## Known traps

- `mgd build` writes `~/Desktop/mgd.desktop` and `~/.local/share/applications/mgd.desktop`. It overwrites an existing launcher.
- `machine-god-desktop` is a snapshot; another session was editing the GWT port files there when it was taken. The origin repo is `~/repos/github_all/entityos-mgd`.
- The `.pyz` here is newer than the `bin/` files of the original API-OMNI-BRAIN checkout (that one still held a 2026-11-25 build); the source in `api-omni-brain/src` is identical to the running `.pyz`.
