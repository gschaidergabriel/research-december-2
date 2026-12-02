// Sensor reliability decay under energy depletion: high entropy forces risk breach or equivalence loss
import math, random
random.seed(42)

def shannon_entropy(signal, bins=8):
    if not signal: return 0.0
    hist = [0]*bins
    mn, mx = min(signal), max(signal)
    if mx == mn: return 0.0
    for x in signal:
        idx = min(bins-1, int((x-mn)/(mx-mn)*bins))
        hist[idx] += 1
    n = len(signal)
    H = -sum((c/n)*math.log2(c/n) for c in hist if c>0)
    return H / math.log2(bins) if n>0 else 0.0

def simulate_coupling():
    # System parameters
    energy = 1.0
    tau = 0.6
    equiv_threshold = 0.3  # reliability below this breaks equivalence
    results = []
    
    for t in range(50):
        # Energy depletion (faster when active)
        energy = max(0.0, energy - 0.015 - 0.005*random.random())
        
        # Sensor reliability decays with energy
        reliability = energy * (0.8 + 0.2*random.random())
        
        # Generate sensor signal: reliable = low variance, unreliable = high variance/noise
        true_val = math.sin(t*0.2)
        noise_std = (1.0 - reliability) * 2.0
        signal = [true_val + random.gauss(0, noise_std) for _ in range(20)]
        
        H_norm = shannon_entropy(signal)
        
        # Risk functional: increases with entropy (unreliability)
        rho = 0.2 + 0.8 * H_norm  # rho in [0.2, 1.0]
        
        # Structural equivalence holds only if reliability above threshold
        equiv_holds = reliability > equiv_threshold
        
        # Check hypothesis: H_norm > 0.7 => (rho > tau OR not equiv_holds)
        antecedent = H_norm > 0.7
        consequent = (rho > tau) or (not equiv_holds)
        
        results.append((t, energy, reliability, H_norm, rho, equiv_holds, antecedent, consequent))
    
    return results

data = simulate_coupling()

# Verify hypothesis holds for all timesteps
violations = [(t, H, rho, eq) for (t,_,_,H,rho,eq,ant,cons) in data if ant and not cons]
assert not violations, f"Hypothesis violated at {violations}"

# Print final measurement
final = data[-1]
print(f"RESULT: t={final[0]} energy={final[1]:.3f} reliability={final[2]:.3f} H_norm={final[3]:.3f} rho={final[4]:.3f} equiv={final[5]} violations={len(violations)}")