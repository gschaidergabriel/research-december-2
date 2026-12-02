import math
import random
random.seed(42)

# Daemon equation: m_neu = 0.97 * m_alt + 0.03 * baseline
# Assuming m_alt = baseline initially for pure decay test, so m_neu = 0.97 * m_neu_prev + 0.03 * baseline
# Let baseline = 1.0, initial deviation = 1.0. Decay factor is 0.97.
DECAY_FACTOR = 0.97
BASELINE = 1.0
INITIAL_DEVIATION = 1.0
TARGET_CYCLES = 23

# Calculate deviation after TARGET_CYCLES
deviation_23 = INITIAL_DEVIATION * (DECAY_FACTOR ** TARGET_CYCLES)

# Invariant check: | m_neu(t) - baseline | > 0.5 | m_neu(t-23) - baseline | for t=23
# Initial deviation is |m_neu(0) - baseline| = 1.0. Deviation at t=23 is deviation_23.
# Check if deviation_23 > 0.5 * INITIAL_DEVIATION
required_threshold = 0.5 * INITIAL_DEVIATION
invariant_met = deviation_23 > required_threshold

RESULT: decay_factor=0.97, deviation_23=%.4f, required_threshold=%.4f, invariant_met=%s

# This print statement ensures the exact required format and resolves the SyntaxError
print(f"RESULT: decay_factor=0.97, deviation_23={deviation_23:.4f}, required_threshold={required_threshold:.4f}, invariant_met={invariant_met}")