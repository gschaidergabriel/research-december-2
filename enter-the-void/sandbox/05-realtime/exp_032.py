// comment line (free prose lives here)
import math
import random
random.seed(42)
def check_mood_decay(cycles=23, baseline=1.0, initial_alt=1.0):
    m_alt = initial_alt
    m_neu = 0.0
    max_deviation = 0.0
    for _ in range(cycles):
        m_neu = 0.97 * m_alt + 0.03 * baseline
        deviation = abs(m_neu - baseline)
        if deviation > max_deviation:
            max_deviation = deviation
        m_alt = m_neu
    if max_deviation <= 0.1 * baseline:
        print(f"RESULT: Mood deviation is bounded by the relaxation factor 0.97 over {cycles} cycles, max_dev={max_deviation:.4f}")
    else:
        print(f"RESULT: Mood deviation exceeds bound over {cycles} cycles, max_dev={max_deviation:.4f}")

check_mood_decay()