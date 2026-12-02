import math
import random
import hashlib

def set_seed(seed=42):
    random.seed(seed)

set_seed()

class GRFState:
    def __init__(self, vec):
        self.vec = list(vec)
    
    def __eq__(self, other):
        return isinstance(other, GRFState) and self.vec == other.vec
    
    def __hash__(self):
        return hash(tuple(self.vec))
    
    def copy(self):
        return GRFState(self.vec)
    
    def dist(self, other):
        return math.sqrt(sum((a-b)**2 for a,b in zip(self.vec, other.vec)))

def generative_mapping_F(R_t, E_t, u_t=None):
    """F: R_{t+1} = F(R_t, E_t) or F(R_t, E_t, u_t) for controlled."""
    dim = len(R_t.vec)
    next_vec = [0.0] * dim
    for i in range(dim):
        base = 0.9 * R_t.vec[i] + 0.1 * E_t.vec[i]
        if u_t is not None:
            base += 0.05 * u_t.vec[i]
        next_vec[i] = base
    return GRFState(next_vec)

def sample_E_t(M_space):
    return random.choice(M_space)

def policy_u(R_t):
    """Control policy: drive state toward origin."""
    u_vec = [-0.1 * x for x in R_t.vec]
    return GRFState(u_vec)

def observation_interface(R):
    """ℰ(R): observable projection - first 8 dims (hardware + mood per daemon_mg)."""
    return tuple(R.vec[:8])

def counterfactual_structure(R, F, M_space, u_t=None):
    """Counterfactual: distribution of next observations under interventions."""
    obs_set = set()
    for _ in range(10):
        E = sample_E_t(M_space)
        R_next = generative_mapping_F(R, E, u_t)
        obs_set.add(observation_interface(R_next))
    return frozenset(obs_set)

def update_rule_signature(R, F, M_space, u_t=None):
    """Hash of update rule behavior: mean next state."""
    sums = [0.0] * len(R.vec)
    count = 20
    for _ in range(count):
        E = sample_E_t(M_space)
        R_next = generative_mapping_F(R, E, u_t)
        for i, v in enumerate(R_next.vec):
            sums[i] += v
    return tuple(round(s/count, 6) for s in sums)

def structural_equiv(R1, R2, F, M_space, u1=None, u2=None):
    """R ≅ R': isomorphism preserving observables, counterfactuals, update rules."""
    if observation_interface(R1) != observation_interface(R2):
        return False
    if counterfactual_structure(R1, F, M_space, u1) != counterfactual_structure(R2, F, M_space, u2):
        return False
    if update_rule_signature(R1, F, M_space, u1) != update_rule_signature(R2, F, M_space, u2):
        return False
    return True

def run_trajectory(R0, steps, F, M_space, policy=None):
    traj = [R0]
    R = R0
    for _ in range(steps):
        E = sample_E_t(M_space)
        u = policy(R) if policy else None
        R = F(R, E, u)
        traj.append(R)
    return traj

def test_H_GRF_Stability():
    dim = 16
    M_space = [GRFState([random.uniform(-1,1) for _ in range(dim)]) for _ in range(50)]
    R0 = GRFState([random.uniform(-1,1) for _ in range(dim)])
    
    traj_intrinsic = run_trajectory(R0, 20, generative_mapping_F, M_space, policy=None)
    traj_controlled = run_trajectory(R0, 20, generative_mapping_F, M_space, policy=policy_u)
    
    equiv_count = 0
    total_checks = 0
    for t in range(1, len(traj_intrinsic)):
        R_t = traj_intrinsic[t-1]
        R_tp1_intrinsic = traj_intrinsic[t]
        R_tp1_controlled = traj_controlled[t]
        
        equiv = structural_equiv(R_tp1_intrinsic, R_tp1_controlled,
                                  generative_mapping_F, M_space,
                                  u1=None, u2=policy_u(R_t))
        if equiv:
            equiv_count += 1
        total_checks += 1
    
    equiv_rate = equiv_count / total_checks
    print(f'Equivalence rate: {equiv_rate:.3f} ({equiv_count}/{total_checks})')
    
    assert equiv_rate >= 0.8, f'Structural equivalence rate {equiv_rate:.3f} below threshold 0.8'
    return equiv_rate

if __name__ == '__main__':
    rate = test_H_GRF_Stability()
    print('GRF_STABILITY_VERIFIED')
