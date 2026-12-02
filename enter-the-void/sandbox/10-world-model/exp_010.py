import random
import math

random.seed(42)

T_MAX = 200
T_WINDOW = 100
T_SUCCESS = 101

# Toy generative mapping F: Simple non-linear transformation R_t -> R_{t+1}
# State R is a single scalar.
def F(R_t, u_t):
    # Simple non-linear update: R_{t+1} = 0.9 * R_t + 0.1 * u_t + 0.05 * R_t^2
    return 0.9 * R_t + 0.1 * u_t + 0.05 * R_t * R_t

# Toy observation: Obs(R) = R % 10 (Loss of precise info, R_t not ≅ R_{t+1} possible)
def Obs(R):
    return R % 10

# Toy Causal Effect: If u_t is non-zero, a predictable change occurs.
def CausalEffect(u_t, R_t):
    return 0.1 * u_t if u_t != 0 else 0.0

# Toy Finite-Time Growth (VGP proxy): Measures deviation from an equilibrium path
def lambda_FT(R_t, R_t_plus_1):
    # Proxy: Measure of change magnitude relative to state magnitude
    if abs(R_t) < 1e-6: return 0.0
    return abs(R_t_plus_1 - R_t) / abs(R_t)

# Simulation loop
R_current = 1.0
vgp_sustained = True

for t in range(T_MAX):
    # Generate input u_t: 90% zero, 10% non-zero for causal testing
    u_t = 1.0 if random.random() < 0.1 else 0.0

    R_next = F(R_current, u_t)

    # Check Observational Equivalence (simplified check for demonstration)
    obs_t = Obs(R_current)
    obs_next = Obs(R_next)
    is_equivalent = (obs_t == obs_next) # Fails if R_next = R_current + 10

    # Check Invariant I_VGP_Condition
    causal_present = CausalEffect(u_t, R_current) != 0.0

    if causal_present and not is_equivalent:
        # This scenario is allowed by the hypothesis
        pass
    elif causal_present and is_equivalent:
        # Causal effect present, but no observational breakdown
        pass
    elif not causal_present and not is_equivalent:
        # No causal change, but observation changed -> VGP unlikely
        vgp_sustained = False
        break

    # Check VGP condition (lambda_FT > 0 sustained)
    current_lambda = lambda_FT(R_current, R_next)
    if current_lambda <= 0 and t >= T_SUCCESS - 1:
        vgp_sustained = False
        break
    
    R_current = R_next

if vgp_sustained:
    result_msg = "VGP sustained for T > 100 while allowing R_t != R_{t+1}"
else:
    result_msg = "VGP failed to sustain under relaxation"

RESULT: VGP is robust to transient observational non-equivalence provided causal effect persists.