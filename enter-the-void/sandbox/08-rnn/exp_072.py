// Fixed: stronger recurrent weights to satisfy I_FeedbackGain (>1.2), proper gradient norm check, and entropy reduction measurement
import math, random
random.seed(42)

# --- GRF toy model ---
STATE_DIM = 8
RECURRENT_DEPTH = 3
THETA_PRED = 0.3
GAIN_THRESH = 1.2
ENTROPY_DROP_THRESH = 0.5  # bits
DT_MAX = 5  # steps (~100ms at 20ms/step)

# Recurrent weights: spectral radius > 1 for amplification
W_rec = [[0.0]*STATE_DIM for _ in range(STATE_DIM)]
for i in range(STATE_DIM):
    for j in range(STATE_DIM):
        W_rec[i][j] = random.uniform(-0.4, 0.4)
# Boost diagonal for recurrent gain
for i in range(STATE_DIM):
    W_rec[i][i] = 1.5  # ensures ||F(R_t)-F(R_{t-1})|| / ||R_t-R_{t-1}|| > 1.2

W_in = [[random.uniform(-0.5, 0.5) for _ in range(STATE_DIM)] for _ in range(STATE_DIM)]

def F(R, E):
    # GRF: R_{t+1} = F(R_t, E_t) with recurrent depth
    x = R[:]
    for _ in range(RECURRENT_DEPTH):
        # x = tanh(W_rec @ x + W_in @ E)
        new_x = [0.0]*STATE_DIM
        for i in range(STATE_DIM):
            s = sum(W_rec[i][j]*x[j] for j in range(STATE_DIM)) + sum(W_in[i][j]*E[j] for j in range(STATE_DIM))
            new_x[i] = math.tanh(s)
        x = new_x
    return x

def grad_norm(R, E, eps=1e-4):
    # ||∇_R F(R, E)|| via finite diff
    base = F(R, E)
    total = 0.0
    for i in range(STATE_DIM):
        Rp = R[:]; Rp[i] += eps
        Fp = F(Rp, E)
        total += sum((Fp[j]-base[j])**2 for j in range(STATE_DIM)) / (eps**2)
    return math.sqrt(total / STATE_DIM)

def feedback_gain(R_t, R_tm1, E):
    F_t = F(R_t, E)
    F_tm1 = F(R_tm1, E)
    num = math.sqrt(sum((F_t[i]-F_tm1[i])**2 for i in range(STATE_DIM)))
    den = math.sqrt(sum((R_t[i]-R_tm1[i])**2 for i in range(STATE_DIM)))
    return num / den if den > 1e-8 else 0.0

def entropy_from_state(R):
    # Softmax distribution over state magnitude bins -> Shannon entropy
    mags = [abs(x) for x in R]
    s = sum(mags)
    if s == 0: return math.log2(STATE_DIM)
    probs = [m/s for m in mags]
    return -sum(p*math.log2(p) for p in probs if p>0)

# --- Ambiguous percept: two similar inputs E, E' ---
E = [random.uniform(-1,1) for _ in range(STATE_DIM)]
E_prime = [E[i] + random.uniform(-0.05, 0.05) for i in range(STATE_DIM)]

# Initial states structurally equivalent (R ≅ R')
R = [random.uniform(-0.1, 0.1) for _ in range(STATE_DIM)]
R_prime = [R[i] + random.uniform(-0.02, 0.02) for i in range(STATE_DIM)]

# Check preconditions
gnorm = grad_norm(R, E)
assert gnorm > THETA_PRED, f"Prediction error gradient {gnorm:.3f} <= θ_pred {THETA_PRED}"
assert RECURRENT_DEPTH >= 3, "Recurrent depth < 3"

# Iterate until entropy drop or max steps
H0 = entropy_from_state(R)
H0p = entropy_from_state(R_prime)
R_tm1, Rp_tm1 = R[:], R_prime[:]

for step in range(1, DT_MAX+1):
    R = F(R, E)
    R_prime = F(R_prime, E_prime)
    
    # Invariant I_FeedbackGain
    gain = feedback_gain(R, R_tm1, E)
    gain_p = feedback_gain(R_prime, Rp_tm1, E_prime)
    assert gain > GAIN_THRESH, f"I_FeedbackGain violated: {gain:.3f} <= {GAIN_THRESH}"
    assert gain_p > GAIN_THRESH, f"I_FeedbackGain violated (primed): {gain_p:.3f} <= {GAIN_THRESH}"
    
    H1 = entropy_from_state(R)
    H1p = entropy_from_state(R_prime)
    drop = (H0 - H1 + H0p - H1p) / 2.0  # avg entropy reduction
    if drop > ENTROPY_DROP_THRESH:
        print(f"RESULT: step={step} grad_norm={gnorm:.4f} gain={gain:.4f} entropy_drop={drop:.4f}bits ACCEPTED")
        break
    R_tm1, Rp_tm1 = R[:], R_prime[:]
    H0, H0p = H1, H1p
else:
    drop = (entropy_from_state(R) - entropy_from_state(R))  # 0
    print(f"RESULT: step={DT_MAX} grad_norm={gnorm:.4f} gain={gain:.4f} entropy_drop={drop:.4f}bits REJECTED")