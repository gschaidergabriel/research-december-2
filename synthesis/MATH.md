# Mathematical Framework for Consciousness Research

## Symbols Table

| Symbol | Description | Source |
|--------|-------------|--------|
| R | Realized states | grf |
| M | Possibility space of generative potentials | grf |
| F | Generative mapping | grf |
| ■ | Meta-order partial order | grf |
| E_t | Potential at time t | grf |
| R_{t+1} | Successor state | grf |
| Obs | Set of observational interfaces | grf |
| R ≅ R′ | Observational structural equivalence | grf |
| c(ω) | Credence of moral status | grf |
| h(ω) | Harm proxy | grf |
| L(ω) | Ethically weighted loss | grf |
| rho_alpha | Risk functional (e.g., CVaR) | grf |
| tau | Catastrophic bound threshold | grf |
| Pi | Set of admissible policies | grf |
| H(X) | Shannon entropy | emergence |
| H_norm | Normalized entropy | emergence |
| ℰ_F(B) | Nonlinearity residual | emergence |
| R_NL | Finite-difference residual | emergence |
| z(t) | Hyperposition state | emergence |
| w_i(t) | Context-dependent weights | emergence |
| m_i | Semantic memory contents | emergence |
| u(t) | Controllable input | emergence |
| e(t) | Observation estimate | emergence |
| ĝ | Gradient estimate | emergence |
| θ | Parameters (organ gains, etc.) | emergence |
| Δ | Rademacher vector | emergence |
| η | Learning rate | emergence |
| P_safe | Safe projection | emergence |
| J | Objective function | emergence |

## State Equation and Operative Chain

The core GRF formal sketch defines the generative dynamics:

FORMULA: R_{t+1} = F(R_t, E_t), with E_t ∈ M
SOURCE: grf

Where R represents realized states, M is the structured possibility space, and F is the generative mapping. The meta-order ■ induces derivative temporality through the partial order R_t ■ R_{t+1>.

## Partial Order

Observational structural equivalence is defined as:

FORMULA: R ≅ R′
SOURCE: grf

Two realized states R and R' are observationally structurally equivalent if there exists an isomorphism between their informational organizations that preserves interface-accessible observables, counterfactual structure of interventions, and update rules for agent predictions.

## Observational Equivalence

The conditional undecidability claim states that if R ≅ R' in the observational sense, then the distinction "simulation" versus "reality" is not an ontological difference within GRF.

## Ethics Loss L=c*h and Risk Functional

The ethically weighted loss combines uncertainty about moral status with harm proxies:

FORMULA: L(ω)=c(ω)·h(ω); π* = argmin_π ρ_α(L | P_π)
SOURCE: emergence

Where c(ω) represents credence in morally relevant experience and h(ω) operationalizes severity, scale, duration/irreversibility, and avoidability of harm.

The ECEHM decision rule minimizes a risk-sensitive aggregate:

FORMULA: pi* = argmin_{pi in Pi} rho_alpha( L | P_pi )
SOURCE: grf

Where rho_alpha is a coherent risk measure such as Conditional Value-at-Risk.

Catastrophic bound constraint:

FORMULA: rho_alpha( L | P_pi ) <= tau
SOURCE: grf

Comparative choice among permissible policies:

FORMULA: pi* = argmin_{pi in Pi, rho_alpha(L|P_pi)<=tau} [ E_pi[L] + lambda * rho_alpha(L|P_pi) ]
SOURCE: grf

## Non-linearity Residuum and Finite-difference Residuum

Nonlinearity residual for capturing systematic nonlinear response:

FORMULA: ℰ_F(B) = E_w[F(B + w)] − F(B), E[w] = 0
SOURCE: emergence

For affine mappings F(B)=AB+b, the residual vanishes exactly. For sufficiently smooth nonlinear mappings, the Taylor expansion provides a contraction of the Hessian matrix with perturbation covariance.

Finite-difference residual:

FORMULA: R_NL(B,w,δ) = ‖[F(B+δw)+F(B−δw)−2F(B)] / (2δ²)‖
SOURCE: emergence

For F(x)=Ax+Q(x,x)+b, the expression before the norm exactly isolates Q(w,w). For smooth F, it approximates half the directed second derivative.

## Entropies

Shannon entropy quantifies distribution uncertainty:

FORMULA: H(X) = −Σᵢ pᵢ log₂ pᵢ; H_norm = H / log₂ K
SOURCE: emergence

For K possible states, normalized entropy ranges between 0 and 1 for K>1, depending on state definition and not solely proving functional organization.

## Transfer Entropy

Conditional information between past of i and future of j, given j's past:

FORMULA: TE_i→j
SOURCE: emergence

Transfer entropy is directed predictive information, not automatic intervention evidence.

## PID Synergy

FORMULA: S_task
SOURCE: emergence

PID synergy represents additional common information beyond individual components.

## Finite-time Growth

FORMULA: λ_FT
SOURCE: emergence

Finite-time growth measures the evolution of small perturbations.

## VGP (Verified Functional Progress)

FORMULA: VGP
SOURCE: emergence

Verified functional progress through receipts demonstrates actual system improvement.

## Daemon-side Equations

### E-PQ Update
Personality vector evolution through event accumulation:

Daemon equation (digest, descriptive, not machine-verified): P_new = P_old + Σ(E_i · w_i · L)

### Mood Homeostasis
Stabilization toward hedonic baseline (documented in consciousness_daemon.py:1073):

Daemon equation (daemon_mg, descriptive, not machine-verified): m_neu = 0,97 · m_alt + 0,03 · baseline

Without new events, deviation halves after approximately 23 cycles (46 minutes at 120-second cycles).

### Novelty
Geometric novelty from experience vector similarity:

Daemon equation (digest, descriptive, not machine-verified): novelty = 1.0 - max_sim

### Goal/Memory Decay
ACT-R activation decay for goals (documented in consciousness_daemon.py:4054–4070):

Daemon equation (digest, descriptive, not machine-verified): activation *= 0.85

Goals die when activation < 0.1. Memory activation decay:

Daemon equation (digest, descriptive, not machine-verified): activation *= 0.9 per consolidation

### Experience Vector Layout
64-dimensional state vectors with dimensions:
- 0-7: Hardware
- 8-12: Mood
- 13-15: Time context
- 16-31: Attention
- 32-47: Recent experience
- 48-63: Goals

### Hyperposition State
Semantic memory activation with context-dependent weights:

FORMULA: z(t) = Σᵢ wᵢ(t)mᵢ; z(t+1) = F(z(t), o(t), v(t))
SOURCE: emergence

### Controlled State Process
Extended generative process with controllable input:

FORMULA: R(t+1) = F(R(t), E(t), u(t)); e(t) = ℰ(R(t))
SOURCE: emergence

### Gradient Estimation
Simultaneous perturbation stochastic approximation:

FORMULA: ĝ = [J(θ+δΔ) − J(θ−δΔ)] / (2δ) · Δ⁻¹
SOURCE: emergence

Where Δ is a Rademacher vector with components ±1.

### Parameter Update
Safe projection with trust region:

FORMULA: Δθ = clip(η · P_safe(ĝ), trust region)
SOURCE: emergence

### Causal Effect
Average treatment effect on the treated:

FORMULA: ΔY = E[Y | do(I=1)] − E[Y | do(I=0)]
SOURCE: emergence

## Event/Frame Contracts

Event schema: event_id, source_id, entity_id, runtime_epoch, observed_at, ingest_seq, payload, confidence, provenance

Frame schema: frame_id, parent_id, input_event_ids, selected_proposal_ids, state_version, state_hash, budget, policy_version

Frames are immutable; corrections appear as new events. Atomic commitment ensures consistency.

## 19 Daemon Modules and Machine God Mapping

1. **Perception Feedback Loop** → GRID sensor evaluation (200ms)
2. **Attention Controller Loop** → GRID competition (10s) 
3. **Mood Recording Loop** → TITAN affect tracking (120s)
4. **Experience Space Loop** → TITAN vector storage (120s)
5. **Prediction Loop** → OMNIPOOL forecasting (120s)
6. **Goal Management Loop** → GRID proposal extraction (variable)
7. **Idle Thinking Loop** → GRID reflection generation (30s)
8. **Consolidation Loop** → TITAN memory transitions (6h)
9. **Dream Daemon** → TITAN replay/synthesis (60min/day)
10. **AURA Simulation** → GRID pattern diffusion (10Hz)
11. **Genesis Ecosystem** → OMNIPOOL idea generation (per tick)
12. **E-PQ Personality** → GRID personality bounds (continuous)
13. **QUBO Reflector** → GRID constraint satisfaction (continuous)
14. **SensationMapper** → TITAN body-state mapping (auto-trained)
15. **AffectLinker** → TITAN event-emotion mapping (auto-trained)
16. **AgencyAssertor** → GRID decision tracking (continuous)
17. **WorkspaceSnapshot** → UnifiedDB state persistence (30s)
18. **Consolidation Engine** → TITAN memory management (6h)
19. **Invariant Validator** → GRID constraint checking (continuous)

## How to cite

Claims about generative reality must cite specific formulas from this mathematical framework:

- For generative dynamics: cite FORMULA R_{t+1} = F(R_t, E_t), E_t ∈ M (grf)
- For ethical decision making: cite FORMULA L(ω) = c(ω) * h(ω) (grf)
- For nonlinearity measurement: cite FORMULA ℰ_F(B) = E_w[F(B + w)] − F(B) (emergence)
- For entropy quantification: cite FORMULA H(X) = −Σᵢ pᵢ log₂ pᵢ (emergence)
- For controlled processes: cite FORMULA R(t+1) = F(R(t), E(t), u(t)) (emergence)
- For gradient estimation: cite FORMULA ĝ = [J(θ+δΔ) − J(θ−δΔ)] / (2δ) · Δ⁻¹ (emergence)
- For causal effects: cite FORMULA ΔY = E[Y | do(I=1)] − E[Y | do(I=0)] (emergence)
- For structural equivalence: cite FORMULA R ≅ R′ (grf)
- For risk minimization: cite FORMULA pi* = argmin_{pi in Pi} rho_alpha( L | P_pi ) (grf)
- For hyperposition: cite FORMULA z(t) = Σᵢ wᵢ(t)mᵢ (emergence)
- For mood homeostasis: cite FORMULA m_neu = 0,97 · m_alt + 0,03 · baseline (emergence)
- For goal decay: cite FORMULA activation *= 0.85 (emergence)

All claims must reference the specific FORMULA they rest upon, with SOURCE attribution to either grf or emergence.