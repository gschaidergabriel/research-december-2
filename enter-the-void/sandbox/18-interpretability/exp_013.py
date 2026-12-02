import math, random
random.seed(42)
def verify_decay(initial_m_neu, baseline, cycles=23, decay_rate=0.99):
    m_neu = initial_m_neu
    for t in range(cycles):
        m_neu = decay_rate * m_neu + (1 - decay_rate) * baseline
    m_neu_23 = m_neu
    m_neu_0 = initial_m_neu
    if cycles == 23:
        check_val = abs(m_neu_23 - baseline) > 0.5 * abs(m_neu_0 - baseline)
        return check_val
initial_m = 1.0
baseline = 0.0
result = verify_decay(initial_m, baseline)
print(f"RESULT: Test outcome: {'PASS' if result else 'FAIL'} on I_DecayRate_Test")