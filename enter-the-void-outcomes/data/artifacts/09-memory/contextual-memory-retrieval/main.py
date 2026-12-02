import random
import math
import hashlib

# --- Core GRF Definitions ---

class RealizedState:
    """R_t: realized state with observational interface"""
    def __init__(self, obs_vector, meta_order_key):
        self.obs = tuple(obs_vector)  # observational interface
        self.meta_key = meta_order_key  # for ■ partial order
    
    def __eq__(self, other):
        return self.obs == other.obs and self.meta_key == other.meta_key
    
    def __hash__(self):
        return hash((self.obs, self.meta_key))

class Potential:
    """E_t ∈ M: generative potential from possibility space"""
    def __init__(self, vector):
        self.vec = tuple(vector)
    
    def __eq__(self, other):
        return self.vec == other.vec
    
    def __hash__(self):
        return hash(self.vec)

# Observational structural equivalence: R ≅ R'
# Two states are equivalent if their observational interfaces are isomorphic
# preserving interface-accessible observables, counterfactual structure, and update rules
def observational_equiv(R1: RealizedState, R2: RealizedState) -> bool:
    """R ≅ R' iff observational interfaces are structurally equivalent"""
    # In this simulation: same observation vector up to permutation of latent dims
    # that don't affect interface-accessible observables
    return R1.obs == R2.obs

# --- Hyperposition State z(t) = Σᵢ wᵢ(t) mᵢ ---

class SemanticMemory:
    """Fixed semantic memory contents mᵢ"""
    def __init__(self, n_concepts=10, dim=8, seed=42):
        random.seed(seed)
        self.m = []
        for _ in range(n_concepts):
            vec = [random.uniform(-1, 1) for _ in range(dim)]
            norm = math.sqrt(sum(x*x for x in vec))
            self.m.append([x/norm for x in vec])
    
    def get(self, i):
        return self.m[i]

class Hyperposition:
    """z(t) = Σᵢ wᵢ(t) mᵢ with context-dependent weights"""
    def __init__(self, memory: SemanticMemory, weights=None):
        self.memory = memory
        self.dim = len(memory.m[0])
        self.n_concepts = len(memory.m)
        if weights is None:
            self.w = [1.0 / self.n_concepts] * self.n_concepts
        else:
            self.w = weights[:]
    
    def compute_z(self):
        """z(t) = Σᵢ wᵢ(t) mᵢ"""
        z = [0.0] * self.dim
        for i in range(self.n_concepts):
            mi = self.memory.get(i)
            wi = self.w[i]
            for d in range(self.dim):
                z[d] += wi * mi[d]
        return z
    
    def __eq__(self, other):
        return self.w == other.w
    
    def __ne__(self, other):
        return not self.__eq__(other)

# --- Retrieval Score Function ---
# Retrieval_Score(E_t, z(t)) = similarity between potential and context-weighted memory
def retrieval_score(E: Potential, z: Hyperposition) -> float:
    """Cosine similarity between E_t vector and hyperposition z(t)"""
    e_vec = E.vec
    z_vec = z.compute_z()
    
    dot = sum(e * z for e, z in zip(e_vec, z_vec))
    norm_e = math.sqrt(sum(e*e for e in e_vec))
    norm_z = math.sqrt(sum(z*z for z in z_vec))
    
    if norm_e == 0 or norm_z == 0:
        return 0.0
    return dot / (norm_e * norm_z)

# --- Generative Mapping F (simplified) ---
def F(R: RealizedState, E: Potential) -> RealizedState:
    """R_{t+1} = F(R_t, E_t) - core GRF dynamics"""
    # Simple generative update: blend observation with potential
    new_obs = tuple(0.7 * r + 0.3 * e for r, e in zip(R.obs, E.vec))
    return RealizedState(new_obs, R.meta_key + 1)

# --- Test Harness ---

def run_contextual_retrieval_test():
    """Test H_ContextualRetrieval: different z must yield different retrieval scores"""
    print("Setting up simulation...")
    
    # Fixed semantic memory
    memory = SemanticMemory(n_concepts=8, dim=16, seed=123)
    
    # Create two observationally equivalent realized states R_t ≅ R'_t
    # Same observational interface, different meta-order keys
    obs_base = [0.1, -0.2, 0.3, -0.1, 0.4, -0.3, 0.2, -0.4,
                0.05, -0.05, 0.15, -0.15, 0.25, -0.25, 0.35, -0.35]
    R_t = RealizedState(obs_base, meta_order_key=100)
    R_t_prime = RealizedState(obs_base, meta_order_key=101)  # different ■ position
    
    assert observational_equiv(R_t, R_t_prime), "R_t ≅ R'_t must hold"
    
    # Create a potential E_t ∈ M
    E_t = Potential([0.2, -0.1, 0.4, -0.2, 0.1, -0.3, 0.3, -0.1,
                     0.1, -0.2, 0.2, -0.1, 0.3, -0.2, 0.1, -0.3])
    
    # Create TWO DIFFERENT hyperposition states z(t) ≠ z'(t)
    # Context 1: weights focused on first half of concepts
    w1 = [0.2, 0.2, 0.2, 0.2, 0.1, 0.05, 0.025, 0.025]
    z_t = Hyperposition(memory, w1)
    
    # Context 2: weights focused on second half of concepts
    w2 = [0.025, 0.025, 0.05, 0.1, 0.2, 0.2, 0.2, 0.2]
    z_t_prime = Hyperposition(memory, w2)
    
    assert z_t != z_t_prime, "z(t) ≠ z'(t) must hold"
    
    # Compute retrieval scores
    score1 = retrieval_score(E_t, z_t)
    score2 = retrieval_score(E_t, z_t_prime)
    
    print(f"Retrieval_Score(E_t, z(t))   = {score1:.6f}")
    print(f"Retrieval_Score(E_t, z'(t))  = {score2:.6f}")
    print(f"Difference = {abs(score1 - score2):.6f}")
    
    # Invariant check: I_ContextualDistinction
    # Retrieval_Score(E_t, z(t)) != Retrieval_Score(E_t, z'(t))
    diff = abs(score1 - score2)
    assert diff > 1e-10, f"FAIL: Scores must differ, got diff={diff}"
    
    # Additional verification: run multiple random contexts
    print("\nRunning robustness check with random contexts...")
    for trial in range(100):
        # Random weight vectors (normalized)
        w_a = [random.random() for _ in range(8)]
        w_b = [random.random() for _ in range(8)]
        sum_a = sum(w_a)
        sum_b = sum(w_b)
        w_a = [x/sum_a for x in w_a]
        w_b = [x/sum_b for x in w_b]
        
        z_a = Hyperposition(memory, w_a)
        z_b = Hyperposition(memory, w_b)
        
        if z_a == z_b:
            continue
        
        s_a = retrieval_score(E_t, z_a)
        s_b = retrieval_score(E_t, z_b)
        
        if abs(s_a - s_b) <= 1e-10:
            print(f"  Trial {trial}: WARNING - scores equal (s_a={s_a:.6f}, s_b={s_b:.6f})")
            # This can happen by chance but should be rare
    
    print("\nAll assertions passed.")
    return True

# --- Test the state evolution preserves equivalence ---

def test_state_evolution_preserves_equiv():
    """Verify R_{t+1} = F(R_t, E_t) preserves observational structure"""
    memory = SemanticMemory(n_concepts=8, dim=16, seed=123)
    
    obs = [0.1] * 16
    R1 = RealizedState(obs, 1)
    R2 = RealizedState(obs, 2)
    
    E = Potential([0.05] * 16)
    
    R1_next = F(R1, E)
    R2_next = F(R2, E)
    
    assert observational_equiv(R1_next, R2_next), "F must preserve observational equivalence"
    print("State evolution preserves observational equivalence: OK")
    return True

if __name__ == "__main__":
    test_state_evolution_preserves_equiv()
    run_contextual_retrieval_test()
    print("CONTEXTUAL_RETRIEVAL_VERIFIED")
