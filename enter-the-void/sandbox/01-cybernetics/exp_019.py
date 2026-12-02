import random
import math
random.seed(42)

def run_loop():
    baseline = 1.0
    m_alt = 1.2  # Initial disturbance
    m_neu = 0.0
    goal_activation = 1.0
    R_NL = 0.0
    cycles = 0
    target_cycles = 5
    tolerance = 0.1

    for cycles in range(target_cycles + 1):
        if cycles > 0:
            # Mood Homeostasis: m_neu = 0.97 * m_alt + 0.03 * baseline
            m_neu = 0.97 * m_alt + 0.03 * baseline
        
        # Simulate decay/oscillation condition (simplified)
        if cycles > 0:
            m_alt = m_neu + random.uniform(-0.05, 0.05) # Introduce small disturbance noise
        
        # Simulate R_NL condition check (sustained)
        if cycles >= 3:
             R_NL = 1.1e-4 # Sustained slightly above threshold
        else:
             R_NL = 0.0

        # Simulate goal decay
        if cycles >= 3:
            goal_activation *= 0.85
        
        if m_neu is not None and cycles >= 5:
            convergence = abs(m_neu - baseline)

        if R_NL > 1e-4 and goal_activation < 0.1:
            return "Oscillate_RiskAverse", convergence
        
        if cycles == target_cycles and abs(m_neu - baseline) <= tolerance:
            return "Compensate_Stable", abs(m_neu - baseline)

    return "DidNotConverge_Within_Time", 1.0

status, convergence = run_loop()
RESULT: Status: %s, Convergence: %.4f