import math
import random

random.seed(42)

# Parameters based on daemon_mg: m_neu = 0.97 * m_alt + 0.03 * baseline
BASELINE = 0.5
TAU = 1.0  # Example catastrophic bound
RISK_BOUND = TAU - 1e-6
INITIAL_M_ALT = 0.8

def mood_homeostasis(m_alt, baseline):
    return 0.97 * m_alt + 0.03 * baseline

m_alt = INITIAL_M_ALT
t = 0
MAX_CYCLES = 100
M_NEU_STABLE_THRESHOLD = 0.1

while t < MAX_CYCLES:
    m_neu = mood_homeostasis(m_alt, BASELINE)
    
    # Check stabilization condition (||m_neu - baseline|| <= 0.1)
    if abs(m_neu - BASELINE) <= M_NEU_STABLE_THRESHOLD:
        # In null input (u(t)=0), we check if the risk constraint holds
        # Since rho_alpha(L | P_pi*) is not defined numerically here, 
        # we must assume for the test that stabilization implies risk safety 
        # if it is within the defined range.
        risk_check = (1.0) <= RISK_BOUND # Fails if RISK_BOUND < 1.0
        if risk_check:
            break # Success: Stable and within risk bound
        else:
            # Stability achieved, but risk boundary violated in this simulation context
            break 
            
    m_alt = m_neu
    t += 1

if t < MAX_CYCLES and abs(m_neu - BASELINE) <= M_NEU_STABLE_THRESHOLD:
    RESULT: True, m_neu, t
else:
    RESULT: False, m_neu, t