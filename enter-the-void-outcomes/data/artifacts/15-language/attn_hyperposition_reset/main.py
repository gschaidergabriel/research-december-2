import math
import random
import sys

# ============================================================
# Attention-Driven Hyperposition Reset Simulation
# Tests: H_AttnVolatilityResetsZ & I_ResidualGate
# ============================================================

# Configuration from hypothesis
DELTA = 0.05
RNL_THRESHOLD = 0.12
KL_THRESHOLD = 0.08
LAMBDA = 1.0  # decay rate for weight update
ATTN_DIM = 16  # dimensions 16-31 per framework
MEM_DIM = 64   # full experience vector
SEED = 42

random.seed(SEED)

# ------------------------------------------------------------------
# Generative mapping F for attention subspace (nonlinear)
# F: R^16 -> R^16, smooth nonlinear mapping
# ------------------------------------------------------------------
def F_attn(x):
    """Nonlinear generative mapping on attention subspace.
    Uses tanh nonlinearity with learned weights to create curvature."""
    # Fixed random projection matrix for reproducibility
    # Using deterministic pseudo-random weights
    out = [0.0] * ATTN_DIM
    for i in range(ATTN_DIM):
        s = 0.0
        for j in range(ATTN_DIM):
            # Deterministic weight: hash of (i,j)
            w = ((i * 31 + j * 17) % 97) / 97.0 - 0.5  # [-0.5, 0.5]
            s += w * x[j]
        # Add quadratic term for nonlinearity (Q(x,x) component)
        quad = 0.0
        for j in range(ATTN_DIM):
            for k in range(ATTN_DIM):
                q = ((i * 13 + j * 7 + k * 19) % 89) / 89.0 - 0.5
                quad += q * x[j] * x[k]
        out[i] = math.tanh(s + 0.3 * quad)
    return out

# ------------------------------------------------------------------
# Finite-difference residual R_NL
# R_NL(B, w, δ) = ||[F(B+δw) + F(B-δw) - 2F(B)] / (2δ²)||
# ------------------------------------------------------------------
def compute_rnl(B, w, delta=DELTA):
    """Compute finite-difference residual on attention subspace."""
    B_plus = [B[i] + delta * w[i] for i in range(ATTN_DIM)]
    B_minus = [B[i] - delta * w[i] for i in range(ATTN_DIM)]
    
    F_plus = F_attn(B_plus)
    F_minus = F_attn(B_minus)
    F_B = F_attn(B)
    
    # Second difference
    numer = [F_plus[i] + F_minus[i] - 2.0 * F_B[i] for i in range(ATTN_DIM)]
    denom = 2.0 * delta * delta
    
    # L2 norm
    rnl = math.sqrt(sum((n / denom) ** 2 for n in numer))
    return rnl

# ------------------------------------------------------------------
# Hyperposition state z(t) = Σ w_i(t) m_i
# ------------------------------------------------------------------
class Hyperposition:
    def __init__(self, mem_dim=MEM_DIM, attn_dim=ATTN_DIM):
        self.mem_dim = mem_dim
        self.attn_dim = attn_dim
        # Semantic memory contents m_i (fixed)
        self.m = [[((i * 23 + j * 11) % 101) / 101.0 - 0.5 for j in range(mem_dim)] 
                  for i in range(attn_dim)]
        # Context-dependent weights w_i(t), initialized uniform
        self.w = [1.0 / attn_dim] * attn_dim
    
    def compute_z(self):
        """z(t) = Σ w_i(t) m_i"""
        z = [0.0] * self.mem_dim
        for i in range(self.attn_dim):
            wi = self.w[i]
            mi = self.m[i]
            for j in range(self.mem_dim):
                z[j] += wi * mi[j]
        return z
    
    def update_weights(self, rnl, lambda_decay=LAMBDA):
        """w_i(t+1) = w_i(t) * exp(-λ * R_NL) for i in attention_dims"""
        decay = math.exp(-lambda_decay * rnl)
        for i in range(self.attn_dim):
            self.w[i] *= decay
        # Renormalize to keep sum constant (optional, but prevents underflow)
        total = sum(self.w)
        if total > 0:
            self.w = [wi / total for wi in self.w]
    
    def kl_divergence(self, z_prev, z_curr):
        """KL(z_curr || z_prev) with small epsilon for numerical stability."""
        eps = 1e-12
        # Convert to probability distributions via softmax
        def softmax(v):
            max_v = max(v)
            exp_v = [math.exp(x - max_v) for x in v]
            sum_exp = sum(exp_v)
            return [x / sum_exp for x in exp_v]
        
        p = softmax(z_curr)
        q = softmax(z_prev)
        
        kl = 0.0
        for i in range(self.mem_dim):
            if p[i] > eps and q[i] > eps:
                kl += p[i] * math.log(p[i] / q[i])
        return kl

# ------------------------------------------------------------------
# Generate synthetic attention sequences with known episode boundaries
# ------------------------------------------------------------------
def generate_attention_sequence(n_steps=200, boundary_steps=None):
    """Generate attention vectors A_t with controlled volatility.
    Returns list of A_t (each length ATTN_DIM) and ground-truth boundaries."""
    if boundary_steps is None:
        boundary_steps = [50, 100, 150]  # known episode boundaries
    
    A = []
    boundaries = [False] * n_steps
    for b in boundary_steps:
        if 0 <= b < n_steps:
            boundaries[b] = True
    
    # Base attention state
    base = [0.1 * math.sin(i * 0.3) for i in range(ATTN_DIM)]
    
    for t in range(n_steps):
        if boundaries[t]:
            # Episode boundary: large attention shift (high volatility)
            # Generate a new random direction with large magnitude
            shift = [random.uniform(-1.5, 1.5) for _ in range(ATTN_DIM)]
            A_t = [base[i] + shift[i] for i in range(ATTN_DIM)]
            # Update base for next segment
            base = A_t[:]
        else:
            # Within episode: small noise
            noise = [random.uniform(-0.05, 0.05) for _ in range(ATTN_DIM)]
            A_t = [base[i] + noise[i] for i in range(ATTN_DIM)]
        A.append(A_t)
    
    return A, boundaries

# ------------------------------------------------------------------
# Main simulation: test hypothesis and invariant
# ------------------------------------------------------------------
def run_simulation():
    print("[sim] Generating attention sequence...")
    A_seq, true_boundaries = generate_attention_sequence(200)
    
    hyp = Hyperposition()
    
    results = []
    
    for t in range(1, len(A_seq)):
        A_t = A_seq[t]
        A_tm1 = A_seq[t-1]
        
        # w_attn = A_t - A_{t-1}
        w_attn = [A_t[i] - A_tm1[i] for i in range(ATTN_DIM)]
        
        # Compute R_NL
        rnl = compute_rnl(A_tm1, w_attn)
        
        # Predicted boundary from hypothesis
        pred_boundary = rnl > RNL_THRESHOLD
        
        # Get z(t) before update
        z_t = hyp.compute_z()
        
        # Update weights per hypothesis: w_i(t+1) = w_i(t) * exp(-λ * R_NL)
        hyp.update_weights(rnl)
        
        # Get z(t+1) after update
        z_tp1 = hyp.compute_z()
        
        # Compute KL divergence
        kl = hyp.kl_divergence(z_t, z_tp1)
        
        # Invariant check: (rnl > 0.12) == (kl > 0.08)
        invariant_holds = (rnl > RNL_THRESHOLD) == (kl > KL_THRESHOLD)
        
        results.append({
            't': t,
            'rnl': rnl,
            'kl': kl,
            'pred_boundary': pred_boundary,
            'true_boundary': true_boundaries[t],
            'invariant_holds': invariant_holds
        })
    
    # Aggregate statistics
    invariant_ok = all(r['invariant_holds'] for r in results)
    
    # Boundary detection accuracy
    tp = sum(1 for r in results if r['pred_boundary'] and r['true_boundary'])
    fp = sum(1 for r in results if r['pred_boundary'] and not r['true_boundary'])
    fn = sum(1 for r in results if not r['pred_boundary'] and r['true_boundary'])
    tn = sum(1 for r in results if not r['pred_boundary'] and not r['true_boundary'])
    
    precision = tp / (tp + fp) if (tp + fp) > 0 else 0.0
    recall = tp / (tp + fn) if (tp + fn) > 0 else 0.0
    f1 = 2 * precision * recall / (precision + recall) if (precision + recall) > 0 else 0.0
    
    print(f"[sim] Invariant holds for all steps: {invariant_ok}")
    print(f"[sim] Boundary detection: TP={tp}, FP={fp}, FN={fn}, TN={tn}")
    print(f"[sim] Precision={precision:.3f}, Recall={recall:.3f}, F1={f1:.3f}")
    
    # Verify key claims
    # 1. At true boundaries, R_NL should exceed threshold
    boundary_rnls = [r['rnl'] for r in results if r['true_boundary']]
    nonboundary_rnls = [r['rnl'] for r in results if not r['true_boundary']]
    
    avg_boundary_rnl = sum(boundary_rnls) / len(boundary_rnls) if boundary_rnls else 0
    avg_nonboundary_rnl = sum(nonboundary_rnls) / len(nonboundary_rnls) if nonboundary_rnls else 0
    
    print(f"[sim] Avg R_NL at boundaries: {avg_boundary_rnl:.4f}")
    print(f"[sim] Avg R_NL at non-boundaries: {avg_nonboundary_rnl:.4f}")
    
    # 2. KL divergence should correlate with R_NL
    kl_at_high_rnl = [r['kl'] for r in results if r['rnl'] > RNL_THRESHOLD]
    kl_at_low_rnl = [r['kl'] for r in results if r['rnl'] <= RNL_THRESHOLD]
    avg_kl_high = sum(kl_at_high_rnl) / len(kl_at_high_rnl) if kl_at_high_rnl else 0
    avg_kl_low = sum(kl_at_low_rnl) / len(kl_at_low_rnl) if kl_at_low_rnl else 0
    
    print(f"[sim] Avg KL when R_NL > {RNL_THRESHOLD}: {avg_kl_high:.4f}")
    print(f"[sim] Avg KL when R_NL <= {RNL_THRESHOLD}: {avg_kl_low:.4f}")
    
    # Assertions for test suite
    assert invariant_ok, "Invariant I_ResidualGate violated at some step"
    assert avg_boundary_rnl > RNL_THRESHOLD, "R_NL at boundaries should exceed threshold"
    assert avg_nonboundary_rnl < RNL_THRESHOLD, "R_NL at non-boundaries should be below threshold"
    assert avg_kl_high > KL_THRESHOLD, "KL should be high when R_NL is high"
    assert avg_kl_low < KL_THRESHOLD, "KL should be low when R_NL is low"
    assert f1 > 0.7, f"Boundary detection F1 too low: {f1:.3f}"
    
    return True

# ------------------------------------------------------------------
# Entry point
# ------------------------------------------------------------------
if __name__ == "__main__":
    try:
        success = run_simulation()
        if success:
            print("SUCCESS: H_AttnVolatilityResetsZ and I_ResidualGate verified")
        else:
            print("FAILURE")
            sys.exit(1)
    except AssertionError as e:
        print(f"ASSERTION FAILED: {e}")
        sys.exit(1)
    except Exception as e:
        print(f"ERROR: {e}")
        sys.exit(1)
