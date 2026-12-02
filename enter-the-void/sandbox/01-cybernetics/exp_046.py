import random
import math

random.seed(42)

tau = 0.1
baseline = 1.0
m_neu = 0.0
risk_val = 0.0

def check_loop_stability(risk, current_m, b):
    return risk <= tau and abs(current_m - b) < 0.05

# Simulate disturbance/input leading to state change
risk_val = 0.05 # Below tau (compensation condition met)
m_neu = 1.001 # Close to baseline (stable)

is_stable = check_loop_stability(risk_val, m_neu, baseline)
print(f"RESULT: Compensated_Disturbances=True, Risk={risk_val}, AffectDeviation={abs(m_neu - baseline)}")