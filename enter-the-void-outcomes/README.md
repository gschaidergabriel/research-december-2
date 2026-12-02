# Enter the Void: outcomes

Private record of the work done in this session family: the Machine God port of the GWT with its pre-stages, immune system and roles, and the 20-expert consciousness-daemon research with the daemon built into Machine God. Everything below is measured from files or commands in the lab (`enter-the-void`) and in `entityos-mgd`; limits are listed honestly at the end. Functional design only: no claim that anything here experiences anything.

## 1. The 3-hour research run (lab `enter-the-void`)

- wall clock 171.3 min (01:49 to 04:41 incl. two omnipool hangs and one restart), 4739 successful model calls, 19.3 M free tokens (summed from analytics/events.jsonl over all process restarts), 47463 failed call events (most of them from the two outages); models only through the omnipool (API-OMNI-BRAIN), stub=False
- room: 3957 messages {'clay': 2857, 'clay_invalid': 407, 'sandbox': 573, 'artifact': 120}
- replication verdicts (mechanical: share of EVIDENCE lines that resolve to an existing room message or an exact quote in the named source): {'ACCEPTED': 935, 'REJECTED': 1750, 'UNTESTED': 147, 'PENDING': 251, 'UNKNOWN': 11, 'UNVERIFIED': 59, 'N': 6, 'UNREVIEWED': 16, 'text': 4, 'Provisional': 2, '?': 8, 'Verified': 2, 'Control': 1, 'invariant': 1, 'H_NL_Path_Selection': 1, 'Accepted': 6, 'Pending': 1, 'pending': 6, 'P': 3, 'CHALLENGED': 2, 'UNCERTAIN': 4, 'True': 1, 'H_StructuralVGP': 1, 'UNRESOLVED': 2, 'null': 1, 'UNREVIE': 4, 'REQUIRES_FURTHER_TESTING': 1, 'WARNING_IMMINENT_DECAY_BOUND_VIOLATION': 1, 'Inconclusive': 1, 'UNISSUED': 1, 'Fail': 1, 'Uncertainty': 1, '20': 1, 'Semantic': 1, 'False': 1}
- sandbox experiments: 573, exit 0: 246 (bubblewrap, no network, only the expert's directory writable)
- finished artifacts announced: 120, verified by re-run in a fresh sandbox at publish time: 64; independent re-run by `checks/artifacts.py`: ARTIFACTS_OK 59 artifacts from 20 experts
- papers in ClayCode: 20 (parsing: 20), blog posts: 194
- models used (calls): nvidia/nemotron-3-nano-omni-30b-a3b-reasoning 814; program+stepfun-ai/step-5-preview 792; stepfun-ai/step-5-preview 604; nvidia/nemotron-3.5-lightning-30b-a3b 496; poolside/laguna-xs-2.1 340; nvidia/nemotron-3.5-bolt-e4b 316; minimaxai/minimax-m3.1-flash 292; nvidia/nemotron-3-ultra-550b-a55b 268
- inputs: the GRF paper, the Emergence Engineering paper, the GRF implementation bridge, the daemon-into-Machine-God document, the Project-Frankenstein daemon sources; framework distilled in `data/MATH.md` (formulas quoted verbatim, checked by `checks/math_verbatim.py`)
- synthesis and spec: `data/SYNTHESIS.md`, `data/DAEMON_SPEC.clay` (every hypothesis cites an existing room id, checked by `checks/daemon_spec.py`)

## 2. Lab gates (evidence)

| gate | met | title | evidence |
|---|---|---|---|
| G1 | yes | this lab is a PRIVATE GitHub repository | automatic-evidence=v1; definition-sha256=ddfb4853bc303485c61808cc4be3d32bdc9410ee434972bd2031183fbb69235c; exi |
| G2 | yes | every model call of the harness goes through the omnipool only (no provider URL, no key, n | automatic-evidence=v1; definition-sha256=2a04c3cf5b3377598190331b5fe861accd843f8238cdc942559cc877f6a55582; exi |
| G3 | yes | harness unit tests pass (omni client, ClayCode parser, sandbox, room, budget) | automatic-evidence=v1; definition-sha256=cce0d3c096dd10730de2891e67554cd32277a448e53f857851f4d34a1a1a9605; exi |
| G4 | yes | secret scan is clean over the whole tree | automatic-evidence=v1; definition-sha256=72ed85f52abb946837be2edba7816168dadbe10881e637f003dca844db9ee17e; exi |
| G5 | yes | end-to-end dry run with a stub model (20 experts, room, sandbox, papers, verdicts) complet | automatic-evidence=v1; definition-sha256=6ff82ea919da7399dfbbc636f67f37a730646e0d7c1e68646a1f2fbffe8c2bd2; exi |
| G6 | yes | MATH.md (the framework the experts must think in) quotes every formula verbatim from the t | automatic-evidence=v1; definition-sha256=c6d3b4e3b38ff5c4d0160505bbb5732d9593e752214e2704a93f2f097467782b; exi |
| G7 | yes | live smoke: at least 15 of 20 experts get a real reply through the omnipool | automatic-evidence=v1; definition-sha256=ab0e3fd5fb92ac14c1b58ea33433ec73da80826f479d8739e22e7f1a8b3aeb7b; exi |
| G8 | yes | the real run lasted at least 170 minutes, wall clock, with 20 experts, room messages, blog | automatic-evidence=v1; definition-sha256=9cfee920810f9826232258c3f9685e807d9a5ccf6e957a1a4cc1b3aa396e97f3; exi |
| G9 | yes | the expert-to-expert messages are ClayCode and parse (at least 90 percent) | automatic-evidence=v1; definition-sha256=47aa4befb904c9b122a96c3c3a16b90eaba4fe89e63bfdbe79b1b394021d0bde; exi |
| G10 | yes | SYNTHESIS.md and DAEMON_SPEC.clay exist, the spec parses, every hypothesis cites room evid | automatic-evidence=v1; definition-sha256=469d8bd106c8d3d7cafbd955f04381790b9b0f819d8d2f07a989e8c96ab716b9; exi |
| G11 | yes | the consciousness daemon module in Machine God passes its unit tests and holds no provider | automatic-evidence=v1; definition-sha256=b8c31d6c9b8e1d38728e2cd5c737c1bb4ad4b4d9755762051452825b14a6699e; exi |
| G12 | yes | the daemon runs inside the Machine God VM and posts to the GWT (live test) | automatic-evidence=v1; definition-sha256=66688be7c733accec2969befdf7a56db02ea1c2ddff1ebd9a83dd7d6a837eaef; exi |
| G13 | yes | the Machine God full ledger is still met after the port | automatic-evidence=v1; definition-sha256=05bbee9b3edfeff1f9c8d7ba541fc9ef6b4704dc5ccea05d141ed5e7ad2909ab; exi |
| G15 | yes | finished artifacts: at least 20 verified (re-run by the program in a fresh sandbox) from a | automatic-evidence=v1; definition-sha256=94b29524e69c009a478b8224b30a4a3d749dac08a5878920f1acd49c72e15cfb; exi |
| G14 | yes | the outcomes repository exists (private), created last | automatic-evidence=v1; definition-sha256=a5f7b183deb8a559d1510b32e50e50c3ad30c6b5a9fa6f64b86ab3f97c84f133; exi |

## 3. Machine God (repo `entityos-mgd`)

Delivered earlier in this session family (all in the Debian guest, omnipool-only, no local model):
- GWT port from OMEGA incl. router, hook pair, signals and the evaluation text
- Okulus (seeing/hearing pre-stage) and the thinking Vorstufe: cognitive offloading by pre-filtering; the main model only receives the evaluation
- head-of-GWT immune system: shadow/armed, bounded knob steps, settle check, daily improvement, own db, cooldown fix
- Free API roles tab with live respawn button (ban 900 s, probe up to 3 models, stable ranking)
- boot grace for the unit restarter (START_GRACE_S), collectors (EPQ mood, Retina percept), keep-going ledger + session-bound Stop-hook scope
- consciousness daemon `mgd_cdaemon.py` (this run): 9 loops, 64-dim experience vector, hash-chained frames in its own db, omnipool-only idle reflection, router kinds `cdaemon.*`, `/api/cdaemon`, VM-tested

### EEA layer (event-driven, next to the ticks; `data/EEA.md`, bench raw data `data/eea_bench_seed1_n30.json`)

- source: FRANKENSTEIN EEA v1.0 paper; adapted as a hybrid: the nine periodic ticks stay, an event-driven layer runs beside them (shadow by default, hybrid = one extra idle reflection per ignition)
- pressure model, typed event scheduler, ignition gate with hysteresis/refractory/CVaR/budget/stability, Lyapunov watchdog, append-only db with exact replay and hash receipts
- measurement channels kept separate: normalized entropy, transfer entropy, PID synergy (Williams-Beer), effective information / causal emergence, each with permutation null and sample count; diagnostics only
- hyperposition field (weighted semantic items that keep identity), GRID six-phase pipeline (proposal to reentry), offline SPSA optimizer with review-gated promotion receipts (never run at runtime)
- tests: 82 host tests; VM checks t_eea, t_cdaemon, t_gwt; ledger G18-G20 in the Machine God gate file; synthetic bench A-G with the negative result D>C refuted kept as is

Machine God gate ledger (`data/MACHINE_GOD_GATES.md`): 20 gates, 0 unchecked.

Commits of this session family in `entityos-mgd`:

```
75f6948 gates: add G18-G20 for the EEA layer (host tests, VM shadow run, honest limits); all 20 met
d90dcc3 EEA: transfer entropy, PID synergy, effective information/causal emergence, hyperposition field, offline SPSA with review-gated receipts, GRID six-phase pipeline; wired as diagnostics + hybrid ignition path
5d415dd EEA layer next to the ticks: math, gate, store, bench A-G, shadow/hybrid wiring, VM test
2c4a0b5 cdaemon: ECEHM policy selection (CVaR), R_NL residual from the lab spec
cf3a539 cdaemon: functional consciousness daemon in Machine God (omnipool-only, hash-chained frames, GWT posts), VM-verified
e38cb08 gates: evidence, all 17 met (frank-gate done rc=0)
a78bae6 gates: G13-G16 run on the test port 8861 (8851 is held by another process)
51bec62 gates: suite gate counts every script, G17 keep-going, docs/KEEP_GOING.md
03049e4 gwt immune: armed live check in the VM (throw-away clone), cooldown bug found live (planned rows no longer hold back the first armed step), arm endpoint, COOLDOWN_S flag
e865e59 gwt: EPQ mood and Retina percept collectors post into the router (own producers, deduped by the router), tests, VM check
95e1571 immune: start grace so the GUI is not restarted at every boot (test-first, measured cause)
951786a feat: free API roles tab (see head/vorstufe/okulus models, probe, respawn with live proof); stable pick order
ac63039 gates: evidence, all 11 met (frank-gate done rc=0)
f3a61d4 gwt: pre-stages Okulus (seeing/hearing) and Vorstufe (thinking), evaluation text for the main entity, own db for Okulus, tests, docs, gates G9-G11
a2393c7 gates: evidence, all 8 met (frank-gate done rc=0)
96ef42d gates: run the VM suite on port 8861 (8851 is held by another process)
999532f gwt immune: head of the GWT (read-only world view of unified.db, ChatGPT second opinion via omnipool when offered, code edits for port/router/hook on a copy), persona updated
cef6d9f gwt: immune system (own db, frozen smallH persona, equilibrium with settle/rollback, omnipool best-coding-model, daily improver with replay), router tuning + outcome ring, GUI thread/endpoints, gates G7/G8
7ccf4b9 gwt: signal router (who/what/how/when/why, calibration), GUI endpoints, collectors, hook collect flag, tests/run_all.sh, GATES.md
6d1b868 gwt router: spec + acceptance tests first (who/what/how/when/why, calibration)
a63f77d gwt: hook pair (UserPromptSubmit cycle, Stop learn) injected into guest settings via sync; status shows hook_events
b55748e gwt: acceptance tests for the guest hook pair (tests first, module follows)
78f6ae7 gwt: document the wiring endpoints and the test corrections
7917d20 gwt: wire the OMEGA GWT port into the guest - /api/gwt/status, POST cycle/learn/mode, selftest runs mgd_gwt checks, MANIFEST + t_gwt.sh
ece5a7b epq: newest gefuehl layer (EPQ, topics, emotions) live in the guest - state on the brain disk, /api/epq, selftest 128, UI pill
7e14c0e gwt: mgd_gwt.py - Python port of OMEGA's Go GWT (competition, content attribution, soft credit, gap prior, lane registry); 50/50 acceptance checks pass
fbdb5f9 gui: auth mode auto/omni/subscription - the Machine God terminal works through the Omni Brain without a Claude subscription
8c8d8c2 gwt: port spec and acceptance tests for the OMEGA GWT port (tests first, module follows)
cec160c gui: replace the Claude terminal tab (API-key mode) with an Omni Brain tab (same-origin /omni/ proxy of the API-OMNI-BRAIN UI)
3378c0e gwt: guest selftest endpoint and test (Python GWT bus runs in the guest on a copy of the brain schema)
098296a gui: clickable status bar chips, API-key prompt pre-approved, local status.claude.com answer, brain disk, models/connectors UI
649e064 Merge branches 'team-u_app', 'team-u_image' and 'team-u_sync'
d425a7b team/t20261130-090604-1ef8/u_image: Image build
7e68a0a team/t20261130-090604-1ef8/u_app: App implementation
3e56549 team/t20261130-090604-1ef8/u_sync: Sync and audit
d3c5e6c spec: official CLI, later layers, unit contracts
8f63900 spec and acceptance checks for MGD
```

## 4. Honest limits

- All research text is free-model output. Only mechanical checks count: quotes found in the source files, room ids that exist, numbers re-run in a sandbox. A replication verdict is a citation hit rate, not a proof that a claim is true.
- Formulas in the experts' messages that are not quoted from the papers are the experts' own and unverified beyond the sandbox runs.
- The daemon in Machine God is functional: it measures and posts, it makes no claim of experience. Hardware sensing is load/memory/omnibrain reachability only; the PPO subconscious, AURA and the dream phases are not ported.
- Token use and model mix depend on what the free pool offered during the run (rate limits, bans); a rerun will differ.
- EEA: TE/PID/EI run on coarse short series with plug-in estimators; SPSA only on synthetic objectives; the A-G bench is synthetic, so it tests the harness, not the architecture; free models failed to write these modules (hand-written fallback).
- Live model quality of the pre-stages was never measured against answer quality; relief figures there come from character counts.
