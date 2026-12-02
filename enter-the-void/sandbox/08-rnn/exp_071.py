import math, random
random.seed(42)

# Toy recurrent perception daemon
DIM = 16
THETA_PRED = 0.3
MIN_DEPTH = 3
ENTROPY_THRESH = 0.5
GAIN_THRESH = 1.2
DT = 0.02  # 20ms per step, 5 steps = 100ms

def sigmoid(x): return 1/(1+math.exp(-x))
def dsigmoid(y): return y*(1-y)

def F(R, E, W):  # Generative mapping: R_{t+1} = F(R_t, E_t)
    # Nonlinear recurrent transform with top-down E
    return [sigmoid(sum(W[i][j]*R[j] for j in range(DIM)) + E[i]) for i in range(DIM)]

def grad_norm(R, E, W, eps=1e-4):  # ||∇_R F||
    base = F(R, E, W)
    grad = 0.0
    for k in range(DIM):
        Rp = R[:]; Rp[k] += eps
        Rm = R[:]; Rm[k] -= eps
        fp = F(Rp, E, W); fm = F(Rm, E, W)
        for i in range(DIM):
            grad += ((fp[i]-fm[i])/(2*eps))**2
    return math.sqrt(grad)

def entropy(vec):  # H(R|obs) via normalized distribution
    s = sum(vec)
    if s == 0: return 0.0
    p = [v/s for v in vec]
    return -sum(pi*math.log2(pi) for pi in p if pi>0)

def feedback_gain(Rt, Rtm1, E, W):
    Ft = F(Rt, E, W); Ftm1 = F(Rtm1, E, W)
    num = math.sqrt(sum((a-b)**2 for a,b in zip(Ft, Ftm1)))
    den = math.sqrt(sum((a-b)**2 for a,b in zip(Rt, Rtm1)))
    return num/den if den>1e-9 else 0.0

# Initialize weights (fixed)
W = [[random.uniform(-1,1) for _ in range(DIM)] for _ in range(DIM)]
for i in range(DIM): W[i][i] += 2.0  # recurrent self-connections

# Ambiguous input: two similar states R, R' (observationally equivalent)
R = [random.uniform(0.4,0.6) for _ in range(DIM)]
Rp = [r + random.uniform(-0.05,0.05) for r in R]
E = [random.uniform(-0.5,0.5) for _ in range(DIM)]  # top-down potential

# Check preconditions
gn = grad_norm(R, E, W)
depth_ok = MIN_DEPTH >= 3
equiv = math.sqrt(sum((a-b)**2 for a,b in zip(R, Rp))) < 0.2  # R ≅ R'

print(f"Preconditions: ||∇F||={gn:.3f} > {THETA_PRED}? {gn>THETA_PRED}, depth>=3? {depth_ok}, R≅R'? {equiv}")

# Run recurrent loop
H0 = entropy(R)
R_hist = [R]
for step in range(5):  # Δt = 100ms
    R = F(R, E, W)
    R_hist.append(R)

H1 = entropy(R)
delta_H = H0 - H1
gain = feedback_gain(R_hist[-1], R_hist[-2], E, W)

print(f"H0={H0:.3f}, H1={H1:.3f}, ΔH={delta_H:.3f} > {ENTROPY_THRESH}? {delta_H>ENTROPY_THRESH}")
print(f"Feedback gain={gain:.3f} > {GAIN_THRESH}? {gain>GAIN_THRESH}")

# Verify invariant
assert gain > GAIN_THRESH, "Invariant I_FeedbackGain violated"

# Final result
RESULT = f"ΔH={delta_H:.4f} bits, gain={gain:.4f}, ||∇F||={gn:.4f}, equiv={equiv}, depth_ok={depth_ok}"
print(f"RESULT: {RESULT}")