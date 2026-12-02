import math

def adaptive_decay(hw_arousal, k=1.5):
    gamma = 0.97 * math.exp(-k * hw_arousal)
    half_life = math.log(0.5) / math.log(gamma) if gamma < 1.0 else float('inf')
    return gamma, half_life

fixed_gamma = 0.97
fixed_half_life = math.log(0.5) / math.log(fixed_gamma)

results = []
for arousal in [0.71, 0.8, 0.9, 1.0]:
    gamma, hl = adaptive_decay(arousal, k=1.5)
    results.append((arousal, gamma, hl))
    assert hl < 10, f"half-life {hl:.2f} >= 10 at arousal {arousal}"

boundary_arousal = 0.7
boundary_gamma, boundary_hl = adaptive_decay(boundary_arousal, k=1.5)

min_k_for_10 = -math.log(0.933/0.97) / 0.7

print(f"RESULT: fixed_gamma={fixed_gamma:.3f} fixed_half_life={fixed_half_life:.2f} boundary_arousal={boundary_arousal} boundary_gamma={boundary_gamma:.4f} boundary_half_life={boundary_hl:.2f} min_k_for_half_life_10={min_k_for_10:.4f} tested_arousals={[r[0] for r in results]} all_half_lives_under_10={all(r[2] < 10 for r in results)}")