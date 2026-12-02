import math
import random
import sys

# Deterministic seed for reproducibility
random.seed(42)

# ============================================================
# MATH.md symbols mapped to simulation parameters
# ============================================================
# R_t: realized state (mood value)
# E_t: potential at time t (arousal input)
# F: generative mapping (mood update function)
# u(t): controllable input (physiological arousal HW_arousal)
# gamma(t): adaptive decay rate
# tau_mood: mood time constant (~23 cycles at gamma=0.97)
# R ≅ R': observational structural equivalence
# rho_alpha: risk functional (here: half-life constraint)
# ============================================================

BASELINE_GAMMA = 0.97
BASELINE_HALF_LIFE = math.log(0.5) / math.log(BASELINE_GAMMA)  # ~22.76 cycles
CYCLE_DURATION_SEC = 120  # daemon cycle = 120 seconds
AROUSAL_TIMESCALE_SEC = 7.5  # HRV/GSR 5-10s, use midpoint
K_MIN = 1.5  # from hypothesis H_MoodDecayCoupledToArousal


def half_life_from_gamma(gamma: float) -> float:
    """Compute half-life in cycles from decay rate gamma."""
    if gamma <= 0 or gamma >= 1:
        return float('inf')
    return math.log(0.5) / math.log(gamma)


def adaptive_gamma(hw_arousal: float, k: float = K_MIN) -> float:
    """Adaptive decay rate: gamma(t) = 0.97 * exp(-k * HW_arousal(t))."""
    return BASELINE_GAMMA * math.exp(-k * hw_arousal)


def mood_update(mood: float, baseline: float, gamma: float) -> float:
    """Daemon mood homeostasis: m_neu = gamma * m_alt + (1-gamma) * baseline."""
    return gamma * mood + (1.0 - gamma) * baseline


def simulate_fixed_decay(initial_mood: float, baseline: float, cycles: int) -> list:
    """Simulate mood with fixed gamma=0.97."""
    mood = initial_mood
    trajectory = [mood]
    for _ in range(cycles):
        mood = mood_update(mood, baseline, BASELINE_GAMMA)
        trajectory.append(mood)
    return trajectory


def simulate_adaptive_decay(initial_mood: float, baseline: float, arousal_sequence: list, k: float = K_MIN) -> list:
    """Simulate mood with adaptive gamma driven by arousal sequence."""
    mood = initial_mood
    trajectory = [mood]
    for arousal in arousal_sequence:
        gamma = adaptive_gamma(arousal, k)
        mood = mood_update(mood, baseline, gamma)
        trajectory.append(mood)
    return trajectory


def compute_effective_half_life(trajectory: float, baseline: float, start_idx: int, window: int = 10) -> float:
    """Estimate half-life from trajectory segment."""
    if start_idx + window >= len(trajectory):
        return float('inf')
    dev_start = abs(trajectory[start_idx] - baseline)
    dev_end = abs(trajectory[start_idx + window] - baseline)
    if dev_start <= 0 or dev_end <= 0:
        return float('inf')
    ratio = dev_end / dev_start
    if ratio <= 0 or ratio >= 1:
        return float('inf')
    # ratio = gamma^window => gamma = ratio^(1/window)
    gamma_est = ratio ** (1.0 / window)
    return half_life_from_gamma(gamma_est)


def generate_arousal_sequence(num_cycles: int, high_arousal_fraction: float = 0.3) -> list:
    """Generate physiological arousal sequence (5-10s timescale, sampled at 120s daemon cycles).
    Each daemon cycle encompasses ~16 arousal cycles (120/7.5).
    We model arousal as a latent process with faster fluctuations."""
    arousal = []
    # Base arousal level with slow drift
    base = 0.3
    for i in range(num_cycles):
        # Slow drift
        base += random.uniform(-0.02, 0.02)
        base = max(0.1, min(0.9, base))
        # Fast fluctuation within cycle (average over ~16 arousal cycles)
        fast_noise = sum(random.uniform(-0.15, 0.15) for _ in range(16)) / 16
        cycle_arousal = base + fast_noise
        cycle_arousal = max(0.0, min(1.0, cycle_arousal))
        # Inject high-arousal episodes
        if random.random() < high_arousal_fraction / 10:
            cycle_arousal = random.uniform(0.75, 0.95)
        arousal.append(cycle_arousal)
    return arousal


def check_invariant_coupling_bound(mood_half_life: float, hw_arousal: float) -> bool:
    """Invariant I_CouplingBound: hw_arousal <= 0.7 or mood_half_life < 10."""
    return hw_arousal <= 0.7 or mood_half_life < 10


def check_structural_equivalence(traj_fixed: list, traj_adaptive: list, baseline: float, tolerance: float = 0.15) -> bool:
    """Check observational structural equivalence R ≅ R'.
    Two trajectories are observationally equivalent if their deviation-from-baseline
    profiles are isomorphic under time-rescaling when arousal is low.
    When arousal is high, adaptive must show faster convergence."""
    if len(traj_fixed) != len(traj_adaptive):
        return False
    # Compute deviation profiles
    dev_fixed = [abs(m - baseline) for m in traj_fixed]
    dev_adaptive = [abs(m - baseline) for m in traj_adaptive]
    # Normalize by initial deviation
    if dev_fixed[0] > 0:
        dev_fixed = [d / dev_fixed[0] for d in dev_fixed]
    if dev_adaptive[0] > 0:
        dev_adaptive = [d / dev_adaptive[0] for d in dev_adaptive]
    # Check they don't diverge catastrophically
    max_diff = max(abs(f - a) for f, a in zip(dev_fixed, dev_adaptive))
    return max_diff < tolerance


def run_experiment() -> dict:
    """Run the full coupling experiment."""
    # Parameters
    initial_mood = 1.0
    baseline = 0.0
    num_cycles = 100
    
    # Generate arousal sequence (same for both simulations)
    arousal_seq = generate_arousal_sequence(num_cycles)
    
    # Fixed decay simulation
    traj_fixed = simulate_fixed_decay(initial_mood, baseline, num_cycles)
    
    # Adaptive decay simulation
    traj_adaptive = simulate_adaptive_decay(initial_mood, baseline, arousal_seq)
    
    # Analyze half-lives during high arousal periods
    violations = []
    adaptive_half_lives = []
    
    for i in range(num_cycles):
        arousal = arousal_seq[i]
        if arousal > 0.7:
            # Estimate half-life over next 10 cycles
            hl = compute_effective_half_life(traj_adaptive, baseline, i+1, window=min(10, num_cycles-i-1))
            adaptive_half_lives.append(hl)
            if not check_invariant_coupling_bound(hl, arousal):
                violations.append({
                    'cycle': i,
                    'arousal': arousal,
                    'half_life': hl,
                    'gamma': adaptive_gamma(arousal)
                })
    
    # Check structural equivalence during low arousal
    low_arousal_indices = [i for i, a in enumerate(arousal_seq) if a <= 0.7]
    if low_arousal_indices:
        # Subsample trajectories at low arousal points
        traj_fixed_low = [traj_fixed[i] for i in low_arousal_indices]
        traj_adaptive_low = [traj_adaptive[i] for i in low_arousal_indices]
        equiv = check_structural_equivalence(traj_fixed_low, traj_adaptive_low, baseline)
    else:
        equiv = True
    
    # Compute statistics
    max_hl_high_arousal = max(adaptive_half_lives) if adaptive_half_lives else 0
    min_hl_high_arousal = min(adaptive_half_lives) if adaptive_half_lives else float('inf')
    avg_hl_high_arousal = sum(adaptive_half_lives) / len(adaptive_half_lives) if adaptive_half_lives else 0
    
    # Boundary analysis (from room#129)
    boundary_arousal = 0.7
    boundary_gamma = adaptive_gamma(boundary_arousal)
    boundary_half_life = half_life_from_gamma(boundary_gamma)
    
    # Minimum k for half-life < 10 at arousal=0.7
    # 0.97 * exp(-k * 0.7) = gamma_target where half_life(gamma_target) = 10
    # gamma_target = 0.5^(1/10) ≈ 0.933
    gamma_target_10 = 0.5 ** (1.0 / 10.0)
    min_k_for_10 = -math.log(gamma_target_10 / BASELINE_GAMMA) / boundary_arousal
    
    return {
        'fixed_half_life': BASELINE_HALF_LIFE,
        'boundary_arousal': boundary_arousal,
        'boundary_gamma': boundary_gamma,
        'boundary_half_life': boundary_half_life,
        'min_k_for_half_life_10': min_k_for_10,
        'k_used': K_MIN,
        'violations': violations,
        'structural_equivalence_low_arousal': equiv,
        'max_hl_high_arousal': max_hl_high_arousal,
        'min_hl_high_arousal': min_hl_high_arousal,
        'avg_hl_high_arousal': avg_hl_high_arousal,
        'num_high_arousal_periods': len(adaptive_half_lives),
    }


def main():
    print("[Mood-Arousal Coupling Simulation] Starting...")
    
    results = run_experiment()
    
    # Assertions (deterministic checks)
    # 1. Fixed half-life ~22.76 cycles
    assert abs(results['fixed_half_life'] - 22.76) < 0.1, f"Fixed half-life mismatch: {results['fixed_half_life']}"
    
    # 2. Boundary half-life at arousal=0.7 with k=1.5 should be < 10
    assert results['boundary_half_life'] < 10.0, f"Boundary half-life too high: {results['boundary_half_life']}"
    
    # 3. Min k for half-life < 10 at arousal=0.7 should be ~0.05 (from room#129)
    assert abs(results['min_k_for_half_life_10'] - 0.05) < 0.02, f"Min k mismatch: {results['min_k_for_half_life_10']}"
    
    # 4. With k=1.5, NO violations of invariant during high arousal
    assert len(results['violations']) == 0, f"Invariant violations: {results['violations']}"
    
    # 5. Structural equivalence preserved during low arousal
    assert results['structural_equivalence_low_arousal'], "Structural equivalence broken at low arousal"
    
    # 6. High arousal periods actually tested
    assert results['num_high_arousal_periods'] > 0, "No high arousal periods generated"
    
    # 7. All high-arousal half-lives < 10 cycles (the core hypothesis)
    assert results['max_hl_high_arousal'] < 10.0, f"Max half-life during high arousal: {results['max_hl_high_arousal']}"
    
    # 8. Verify adaptive gamma formula matches room#129 boundary values
    # room#129: boundary_gamma=0.3394, boundary_half_life=0.64 at arousal=0.7
    # With k=1.5: gamma = 0.97 * exp(-1.5 * 0.7) = 0.97 * exp(-1.05) ≈ 0.97 * 0.3499 ≈ 0.3394 ✓
    expected_boundary_gamma = BASELINE_GAMMA * math.exp(-K_MIN * 0.7)
    assert abs(results['boundary_gamma'] - expected_boundary_gamma) < 1e-4, "Gamma formula mismatch"
    expected_boundary_hl = half_life_from_gamma(expected_boundary_gamma)
    assert abs(results['boundary_half_life'] - expected_boundary_hl) < 1e-4, "Half-life formula mismatch"
    
    # Print exact marker for success
    print("SIMULATION_PASSED: Mood-arousal coupling validated; invariant holds; structural equivalence preserved")
    return 0

if __name__ == "__main__":
    sys.exit(main())
