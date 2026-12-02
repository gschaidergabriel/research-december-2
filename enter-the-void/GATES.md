# Gates: enter-the-void

OWNS: tools/**, checks/**, tests/**, experts/**, MATH.md, SYNTHESIS.md, DAEMON_SPEC.clay, README.md, room/**, blog/**, papers/**, analytics/**, registry/**

Scope: a 3-hour, 20-expert free-model research run on the consciousness daemon of Project-Frankenstein (functional design target, no consciousness claims), held in a sandbox, communicating in ClayCode, thinking inside the GRF / Emergence Engineering mathematical framework, all models only through the omnipool (API-OMNI-BRAIN) with free tokens; then the daemon built into Machine God (entityos-mgd).

- [x] G1: this lab is a PRIVATE GitHub repository
  CHECK: gh repo view Unsterblich92/enter-the-void --json isPrivate -q .isPrivate
  EXPECT: true
  EVIDENCE: automatic-evidence=v1; definition-sha256=ddfb4853bc303485c61808cc4be3d32bdc9410ee434972bd2031183fbb69235c; exit=0; EXPECT=matched; output-sha256=a17fcf0a2f50e2d495e4f90ce263410edc183add6c62699a2facbccf60410f74; output-bytes=5; shell=/bin/sh; cwd=/home/immortal369/repos/github_all/enter-the-void; path=4f01e9ece6cf/16 entries

- [x] G2: every model call of the harness goes through the omnipool only (no provider URL, no key, no mund_route in tools/)
  CHECK: python3 checks/omni_only.py
  EXPECT: OMNI_ONLY_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=2a04c3cf5b3377598190331b5fe861accd843f8238cdc942559cc877f6a55582; exit=0; EXPECT=matched; output-sha256=c5f4acf9c1712e1865bfe61cd431ce7b7283db619359fd08e588a74df53c4578; output-bytes=13; shell=/bin/sh; cwd=/home/immortal369/repos/github_all/enter-the-void; path=4f01e9ece6cf/16 entries

- [x] G3: harness unit tests pass (omni client, ClayCode parser, sandbox, room, budget)
  CHECK: python3 checks/harness_tests.py
  EXPECT: HARNESS_TESTS_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=cce0d3c096dd10730de2891e67554cd32277a448e53f857851f4d34a1a1a9605; exit=0; EXPECT=matched; output-sha256=32d5235acc6a3083ecffb0c6ee74bf639a99435a0fd902b9c21a1cf0555e4188; output-bytes=36; shell=/bin/sh; cwd=/home/immortal369/repos/github_all/enter-the-void; path=4f01e9ece6cf/16 entries

- [x] G4: secret scan is clean over the whole tree
  CHECK: python3 checks/secrets_clean.py
  EXPECT: SECRETS_CLEAN
  EVIDENCE: automatic-evidence=v1; definition-sha256=72ed85f52abb946837be2edba7816168dadbe10881e637f003dca844db9ee17e; exit=0; EXPECT=matched; output-sha256=77b22d9dc60049d677d3d5cbbee8b1ce3e3b4ccac028e3b37a8f8ee2951dbfe5; output-bytes=14; shell=/bin/sh; cwd=/home/immortal369/repos/github_all/enter-the-void; path=4f01e9ece6cf/16 entries

- [x] G5: end-to-end dry run with a stub model (20 experts, room, sandbox, papers, verdicts) completes
  CHECK: python3 checks/dry_run.py
  EXPECT: DRY_RUN_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=6ff82ea919da7399dfbbc636f67f37a730646e0d7c1e68646a1f2fbffe8c2bd2; exit=0; EXPECT=matched; output-sha256=9275bdc7d170b25824bf9ba1d057e4893aade5e2ddb7f5bf16b2a77e5cf04026; output-bytes=34; shell=/bin/sh; cwd=/home/immortal369/repos/github_all/enter-the-void; path=4f01e9ece6cf/16 entries

- [x] G6: MATH.md (the framework the experts must think in) quotes every formula verbatim from the two papers
  CHECK: python3 checks/math_verbatim.py
  EXPECT: MATH_VERBATIM_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=c6d3b4e3b38ff5c4d0160505bbb5732d9593e752214e2704a93f2f097467782b; exit=0; EXPECT=matched; output-sha256=d791c9f244df9b742e763f3224a41d7929c7a851e83565ba4ce696e140724747; output-bytes=20; shell=/bin/sh; cwd=/home/immortal369/repos/github_all/enter-the-void; path=4f01e9ece6cf/16 entries

- [x] G7: live smoke: at least 15 of 20 experts get a real reply through the omnipool
  CHECK: python3 checks/live_smoke.py
  EXPECT: SMOKE_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=ab0e3fd5fb92ac14c1b58ea33433ec73da80826f479d8739e22e7f1a8b3aeb7b; exit=0; EXPECT=matched; output-sha256=adb8b730b4a2e63d29b94999fe1abaf0448e5e8f5ff4712dcee2b7796a0901d1; output-bytes=12; shell=/bin/sh; cwd=/home/immortal369/repos/github_all/enter-the-void; path=4f01e9ece6cf/16 entries

- [x] G8: the real run lasted at least 170 minutes, wall clock, with 20 experts, room messages, blog posts, 20 papers, replication verdicts
  CHECK: python3 checks/run_complete.py
  EXPECT: RUN_3H_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=9cfee920810f9826232258c3f9685e807d9a5ccf6e957a1a4cc1b3aa396e97f3; exit=0; EXPECT=matched; output-sha256=c96152dd8e759e0276e65ee42e72d0cbff18a69523ff94d8933b2c614913bac6; output-bytes=35; shell=/bin/sh; cwd=/home/immortal369/repos/github_all/enter-the-void; path=4f01e9ece6cf/16 entries

- [x] G9: the expert-to-expert messages are ClayCode and parse (at least 90 percent)
  CHECK: python3 checks/clay_comms.py
  EXPECT: CLAY_COMMS_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=47aa4befb904c9b122a96c3c3a16b90eaba4fe89e63bfdbe79b1b394021d0bde; exit=0; EXPECT=matched; output-sha256=4c82c52ea3aeb9bc440a940ed1fd15f825efb73b1ff7486b7e7c310a4afde17b; output-bytes=27; shell=/bin/sh; cwd=/home/immortal369/repos/github_all/enter-the-void; path=4f01e9ece6cf/16 entries

- [x] G10: SYNTHESIS.md and DAEMON_SPEC.clay exist, the spec parses, every hypothesis cites room evidence
  CHECK: python3 checks/daemon_spec.py
  EXPECT: DAEMON_SPEC_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=469d8bd106c8d3d7cafbd955f04381790b9b0f819d8d2f07a989e8c96ab716b9; exit=0; EXPECT=matched; output-sha256=4523f9020ff64979c29134ea69817977586f4972179a5b4234cbba5ec1a4f51b; output-bytes=29; shell=/bin/sh; cwd=/home/immortal369/repos/github_all/enter-the-void; path=4f01e9ece6cf/16 entries

- [x] G11: the consciousness daemon module in Machine God passes its unit tests and holds no provider URL or key
  CHECK: python3 checks/mgd_unit.py
  EXPECT: MGD_UNIT_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=b8c31d6c9b8e1d38728e2cd5c737c1bb4ad4b4d9755762051452825b14a6699e; exit=0; EXPECT=matched; output-sha256=b927e11897d021a7b49c57d5c843890289293bb45fe785895562dc5ac0162939; output-bytes=15; shell=/bin/sh; cwd=/home/immortal369/repos/github_all/enter-the-void; path=4f01e9ece6cf/16 entries

- [x] G12: the daemon runs inside the Machine God VM and posts to the GWT (live test)
  CHECK: env MGD_GUI_PORT=8861 bash /home/immortal369/repos/github_all/entityos-mgd/tests/t_cdaemon.sh
  EXPECT: CDAEMON_VM_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=66688be7c733accec2969befdf7a56db02ea1c2ddff1ebd9a83dd7d6a837eaef; exit=0; EXPECT=matched; output-sha256=b6199031865839ae750418f91b211407c2883116319ecde2700d686937b4f16c; output-bytes=40; shell=/bin/sh; cwd=/home/immortal369/repos/github_all/enter-the-void; path=4f01e9ece6cf/16 entries

- [x] G13: the Machine God full ledger is still met after the port
  CHECK: cd /home/immortal369/repos/github_all/entityos-mgd && ! grep -qE "^- \[ \] " GATES.md && echo MGD_LEDGER_MET
  EXPECT: MGD_LEDGER_MET
  EVIDENCE: automatic-evidence=v1; definition-sha256=05bbee9b3edfeff1f9c8d7ba541fc9ef6b4704dc5ccea05d141ed5e7ad2909ab; exit=0; EXPECT=matched; output-sha256=da7ebc92b4bdfa8ec7276d991ef9ea2c59e23286f0b9a8dcb6f6e8361762cca7; output-bytes=15; shell=/bin/sh; cwd=/home/immortal369/repos/github_all/enter-the-void; path=4f01e9ece6cf/16 entries

- [x] G15: finished artifacts: at least 20 verified (re-run by the program in a fresh sandbox) from at least 12 experts
  CHECK: python3 checks/artifacts.py
  EXPECT: ARTIFACTS_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=94b29524e69c009a478b8224b30a4a3d749dac08a5878920f1acd49c72e15cfb; exit=0; EXPECT=matched; output-sha256=e7f3c2f72174d850b72efbc373577fb67259314c32cb15a777bfe0c160f1a3c6; output-bytes=42; shell=/bin/sh; cwd=/home/immortal369/repos/github_all/enter-the-void; path=4f01e9ece6cf/16 entries

- [x] G14: the outcomes repository exists (private), created last
  CHECK: python3 checks/outcomes_repo.py
  EXPECT: OUTCOMES_REPO_OK
  EVIDENCE: automatic-evidence=v1; definition-sha256=a5f7b183deb8a559d1510b32e50e50c3ad30c6b5a9fa6f64b86ab3f97c84f133; exit=0; EXPECT=matched; output-sha256=1453d780024dbc8985b03f55993c2ffe22013c2c21bbba0ad92b0b88826c7e77; output-bytes=82; shell=/bin/sh; cwd=/home/immortal369/repos/github_all/enter-the-void; path=4f01e9ece6cf/16 entries
