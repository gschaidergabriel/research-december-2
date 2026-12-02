import math
import random

random.seed(42)

def mood_homeostasis(mood, baseline, decay=0.97, steps=1000):
    trajectory = [mood]
    for _ in range(steps):
        mood = decay * mood + (1 - decay) * baseline
        trajectory.append(mood)
    return trajectory

def half_life(decay):
    return math.log(0.5) / math.log(decay)

def sensitivity_analysis():
    baseline = 0.0
    initial = 1.0
    decays = [0.90, 0.95, 0.97, 0.99, 0.995]
    results = {}
    for d in decays:
        traj = mood_homeostasis(initial, baseline, d, 500)
        hl = half_life(d)
        final_dev = abs(traj[-1] - baseline)
        results[d] = (hl, final_dev)
    return results

def grf_derivation_check():
    # R_{t+1} = F(R_t, E_t) with E_t in M
    # Mood homeostasis: m_{t+1} = theta * m_t + (1-theta) * baseline
    # This is affine: F(m, E) = theta*m + (1-theta)*baseline
    # For affine F, nonlinearity residual E_F = 0 (per emergence:112-115)
    # But theta is FREE - not constrained by GRF structure
    # Any theta in (0,1) yields valid affine F satisfying R_{t+1} = F(R_t, E_t)
    return "theta unconstrained by GRF; any value in (0,1) valid"

results = sensitivity_analysis()
derivation = grf_derivation_check()

print(f"RESULT: half_lives={{{', '.join(f'{d}: {r[0]:.1f}' for d, r in results.items())}}}, final_devs={{{', '.join(f'{d}: {r[1]:.6f}' for d, r in results.items())}}}, grf_derivation={derivation}")