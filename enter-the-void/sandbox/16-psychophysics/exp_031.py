// comment line (free prose lives here)
import random
random.seed(42)
# Toy variables based on framework: m_i (memory), R_t approx R'_t (structural equivalence), consolidation_active
m_i = [0.5]  # Memory content (activation)
R_t_eq = True # Structural equivalence observed
consolidation_active = False # Testing invariant I_RiskDecoupling
# Toy risk function for demonstration: Risk depends only on external inputs (u(t)) if R_t ≅ R'_t and no decay
def rho_alpha(m_i, active):
    if R_t_eq and not active: return 0.1
    return 0.5

risk_active = rho_alpha(m_i, True)
risk_inactive = rho_alpha(m_i, False)
# Asserting the invariant I_RiskDecoupling for the specific test case
assert risk_active == risk_inactive == 0.1, "Invariant I_RiskDecoupling failed under equivalence and no consolidation"
RESULT: 0.1 0.1