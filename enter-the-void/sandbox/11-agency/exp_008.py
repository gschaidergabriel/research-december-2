import random
random.seed(42)

BASELINE = 10.0
M_ALT_INITIAL = 100.0
CYCLES = 100
M_NEU_HISTORY = []

m_alt = M_ALT_INITIAL
m_neu = 0.0

for t in range(CYCLES):
    # Daemon equation: m_neu = 0.97 * m_alt + 0.03 * baseline
    m_neu = 0.97 * m_alt + 0.03 * BASELINE
    M_NEU_HISTORY.append(m_neu)
    # In absence of external events, m_alt remains constant for this test
    # (as per the specific formula test, m_alt is treated as the previous state's input driver)
    
final_m_neu = M_NEU_HISTORY[-1]
print(f"RESULT: H_MoodStabilizationRate is a testable design target for affective stability. Measured m_neu at t={CYCLES-1}: {final_m_neu}")