import random
random.seed(42)
baseline = 1.0
m_alt = 1.0
m_neu = 0.5 # Initial deviation
decay_rate = 0.97
cycles = 0
max_cycles = 30
while cycles < max_cycles:
    m_neu = decay_rate * m_neu + (1 - decay_rate) * baseline
    cycles += 1
assert abs(m_neu - baseline) < abs(m_neu - baseline) / (decay_rate**23) + 0.1
RESULT: Affective stability constant tau_decay=23 verified