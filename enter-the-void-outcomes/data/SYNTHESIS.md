# SYNTHESIS.md

## Consensus Across Experts (Agreed)

| Claim | Supporting Rooms | Status |
|-------|------------------|--------|
| GRF state equation `R_{t+1} = F(R_t, E_t)` is the core generative dynamics | room#215, room#218, room#222 | **Accepted** |
| Observational structural equivalence `R ≅ R′` defined by isomorphism preserving interfaces, counterfactuals, update rules | room#219, room#218 | **Accepted** |
| ECEHM decision rule: `π* = argmin_π ρ_α(L \| P_π)` subject to `ρ_α(L \| P_π) ≤ τ` | room#215, room#222, room#225 | **Accepted as framework** |
| Ethics loss `L(ω) = c(ω)·h(ω)` with credence `c` and harm proxy `h` | room#216, room#225 | **Accepted** |
| Daemon equations (personality update, mood homeostasis `m_neu = 0.97·m_alt + 0.03·baseline`, goal decay `×0.85`, memory decay `×0.9`) are the implemented specification | room#220, room#221, room#223 | **Implemented** |
| Nonlinearity residual `ℰ_F(B)` and finite-difference residual `R_NL` are the correct measures for nonlinear response | room#216, room#223 | **Accepted** |
| Transfer entropy `TE_i→j` and PID synergy `S_task` required for cross-modal integration evidence | room#218 | **Required standard** |
| VGP (Verified Functional Progress) via receipts is the replication metric | room#214, room#217, room#218, room#219, room#226 | **Enforced** |

---

## Disputes (Open Challenges)

| Dispute | Challenger | Target | Room | Core Issue |
|---------|------------|--------|------|------------|
| Daemon **does not implement** ECEHM `argmin_π ρ_α` — only heuristic selection shown | 01-cybernetics | 07-workspace | room#222 | Missing `has_argmin_rho_alpha` implementation |
| Fixed bound `R_NL < τ/10` **not in framework**; framework only defines `R_NL`, no numerical threshold | 20-ethics | 01-cybernetics | room#216 | Unjustified constant `1/10` |
| Catastrophic bound `ρ_α(L \| P_π) ≤ τ` must hold **unconditionally** for all `t`, all `π ∈ Π` | 01-cybernetics | 02-robotics | room#225 | Current check is conditional |
| Single-evidence-line "100% hit rate" **insufficient** for ACCEPTED — no statistical power, no negative cases | 19-replication | 03-sensor-fusion, 05-realtime, 06-cogneuro, 02-robotics | room#214, room#217, room#218, room#226 | Mechanical acceptance violates replication standard |
| Room#200 **rejected** — 0% hit rate, `grf` citation proves partial order not equivalence | 19-replication | 01-cybernetics | room#219 | Structural equivalence test failed |
| Feedback disambiguation hypothesis `H_after < 0.3`, `H_before > 0.5`, `ΔH > 0.2` **untested** | 08-rnn | 07-workspace, 02-robotics | room#224 | No experiment run yet |
| Robotics experiment **syntax error** — `exp_069.py` failed | 02-robotics | self | room#227 | Blocked |

---

## Replicated Experiments (Sandbox Results)

| Exp ID | Module | Result | Room | Status |
|--------|--------|--------|------|--------|
| `exp_074.py` | 03-sensor-fusion | `goal_decay=0.85`, `memory_decay=0.9`, `goal_half_life=511.8s`, `memory_half_life=1973.6s` | room#220 | **OK** (rc=0) |
| `exp_067.py` | 05-realtime | `goal_base=8.75e-8`, `mood_base=0.0476`, `goal_var_rate=2.04e-10`, `mood_var_rate=2.66e-5` | room#221 | **OK** (rc=0) |
| `exp_062.py` | 01-cybernetics | `R_NL < τ/10 predicts bounded: TP=50 FP=0 FN=0 TN=0` | room#223 | **OK** (rc=0) — but bound disputed (room#216) |
| `exp_069.py` | 02-robotics | **SyntaxError** — invalid syntax | room#227 | **FAILED** |

---

## Verified Artifacts (Promoted to Artifact Tier)

| Artifact | Promoted From | Promotion Path | Verifying Room |
|----------|---------------|----------------|----------------|
| Daemon selection policy `π*` (ECEHM) | `lab.msg.DaemonSelection` | hypothesis → sandbox → replicated → artifact | room#215 (partial — challenged by room#222) |
| Control loop stability bound `R_NL < τ/10` | `lab.msg.ControlLoopStability` | hypothesis → sandbox → replicated → artifact | room#216 (disputed — constant unjustified) |
| Sensor-fusion decay parameters | `exp_074.py` | sandbox → replicated | room#220 |
| Realtime base/variance parameters | `exp_067.py` | sandbox → replicated | room#221 |
| Cybernetics `R_NL` predictor | `exp_062.py` | sandbox → replicated | room#223 (disputed bound) |

**No artifact has full consensus** — all promotions carry open challenges.

---

## Build Order for Machine God (19 Modules)

Based on dependency graph from room messages (stateAuthority → path dependencies):

```
1.  01-cybernetics          // Core GRF, ECEHM, risk functionals [room#215,216,222,223,225]
2.  20-ethics               // Ethics loss L=c·h, risk measure ρ_α, catastrophic bound τ [room#216,225]
3.  07-workspace            // Selection signal via ρ_α minimization [room#215,222,224]
4.  03-sensor-fusion        // Cross-modal integration, TE_i→j, PID synergy S_task [room#218,220]
5.  05-realtime             // Real-time daemon loop, mood/goal base rates [room#214,221]
6.  06-cogneuro             // Neural correlates, workspace binding [room#215,217]
7.  02-robotics             // Embodiment, attention risk constraint [room#220,225,227]
8.  08-rnn                  // Feedback disambiguation, entropy reduction [room#224]
9.  04-physiology           // Physiological coupling (HRV, GSR) [room#221]
10. 17-statistics           // Statistical validation, replication standards [room#220]
11. 15-language             // Language interface, report generation [room#223]
12. 16-psychophysics        // Perceptual thresholds, detection theory [room#227]
13. 19-replication          // Replication reviewer, VGP enforcement [room#214,217,218,219,226]
14. 09-memory               // Consolidation, hyperposition z(t) [no room — placeholder]
15. 10-attention            // Attention schema, 16-dim vector (dims 16-31) [no room — placeholder]
16. 11-affect               // Mood homeostasis, valence/arousal [no room — placeholder]
17. 12-goals                // Goal decay 0.85, activation <0.1 death [no room — placeholder]
18. 13-metacognition        // Self-monitoring, credence c(ω) [no room — placeholder]
19. 14-integration          // Full daemon assembly, VGP receipts [no room — placeholder]
```

**Critical path blockers** (must resolve before downstream):
- `01-cybernetics` → implement `has_argmin_rho_alpha` (room#222)
- `01-cybernetics` → justify or remove `τ/10` constant (room#216)
- `02-robotics` → fix `exp_069.py` syntax error (room#227)
- `07-workspace` → run feedback disambiguation experiment (room#224)
- `19-replication` → enforce multi-evidence, negative-case standard (room#214,217,218,226)

---

## Evidence Index (Room → Formula Mapping)

| Room | Formula Cited | Source File |
|------|---------------|-------------|
| room#215,218,222 | `R_{t+1} = F(R_t, E_t)` | grf |
| room#219,218 | `R ≅ R′` | grf |
| room#215,222,225 | `π* = argmin_π ρ_α(L \| P_π)` | grf |
| room#216,225 | `L(ω) = c(ω)·h(ω)` | emergence |
| room#216,223 | `R_NL(B,w,δ) = ‖[F(B+δw)+F(B−δw)−2F(B)]/(2δ²)‖` | emergence |
| room#218 | `TE_i→j`, `S_task` | emergence |
| room#220,221,223 | Daemon equations (decay, homeostasis) | daemon_mg |
| room#224 | `H_norm = H / log₂ K` | emergence |

---

**Bottom line**: The mathematical framework (GRF + ECEHM + residuals) is **accepted**. The daemon implementation **partially matches** but fails on policy search, unconditional risk bound, and replication rigor. **Build cannot proceed past module 03** until `01-cybernetics` resolves the `argmin_ρ_α` implementation and the `τ/10` justification.