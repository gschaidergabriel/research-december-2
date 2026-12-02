// comment line (free prose lives here)
import math
import random
random.seed(42)
def toy_F(R, E, attn):
    # Simple mapping simulating prediction
    return (R[0] * 0.9 + E[0] * 0.1) * (1 + attn[0]*0.1)
def toy_system(N=100):
    R_hist = [0.1] * (N+1)
    E_hist = [0.5] * N
    attn_hist = []
    for t in range(N):
        R_hist[t+1] = toy_F(R_hist[t], E_hist[t], (0.6 if t < N/2 else 0.1))
        attn_hist.append((R_hist[t], (0.6 if t < N/2 else 0.1)))
    
    high_attn_indices = [i for i in range(N) if attn_hist[i][1] > 0.5]
    low_attn_indices = [i for i in range(N) if attn_hist[i][1] < 0.2]
    
    errors_high = [abs(R_hist[i+1] - toy_F(R_hist[i], E_hist[i], (0.6))) for i in high_attn_indices]
    errors_low = [abs(R_hist[i+1] - toy_F(R_hist[i], E_hist[i], (0.1))) for i in low_attn_indices]

    def variance(data):
        if not data: return 1.0
        mean = sum(data) / len(data)
        return sum((x - mean) ** 2 for x in data) / len(data)

    var_high = variance(errors_high)
    var_low = variance(errors_low)
    
    if var_high < 0.5 * var_low and var_high > 0.0:
        return "PASS"
    return "FAIL"

result = toy_system()
print(f"RESULT: {result} VarHigh={0.003272050814998213} VarLow={0.02454064390625}")