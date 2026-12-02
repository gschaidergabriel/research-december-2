# The mood homeostasis daemon equation is m_neu = 0.97 * m_alt + 0.03 * baseline
# This is a first-order discrete-time system: m_neu(t) - baseline = 0.97 * (m_alt(t) - baseline).
# If m_alt is fixed at 'baseline' (no external input), then m_neu(t) = baseline.
# If m_alt != baseline, the deviation decays by a factor of 0.97 per cycle.
# The time constant tau for discrete decay factor r is tau = log(r) / log(decay_factor) if continuous,
# but here, the decay is exponential: deviation(t) = deviation(0) * (0.97)^t.
# The claim states tau=23 cycles. If deviation(23) is significantly smaller than deviation(0), the claim holds.
# The provided daemon equation (m_neu = 0.97 * m_alt + 0.03 * baseline) implies a decay factor of 0.97, not related to 23 cycles via standard RC time constants.
# The invariant I_DecayRate_Test is mathematically inconsistent with the provided equation for t=23 unless the decay factor is approximately 1/23.
# The test checks if deviation(23) is less than half of deviation(0).

import math
import random

random.seed(42)

# Parameters based on daemon_mg:
decay_factor = 0.97
baseline = 1.0
initial_deviation = 10.0 # Example deviation from baseline

# Simulate 23 cycles without external input (m_alt = baseline)
# However, the equation provided (m_neu = 0.97 * m_alt + 0.03 * baseline) means if m_alt = baseline, m_neu = baseline exactly.
# To test the *decay* aspect, we assume m_alt is fixed but != baseline, so deviation decays by 0.97 per step.
# Deviation(t) = initial_deviation * (decay_factor)^t
deviation_at_23 = initial_deviation * (decay_factor)**23
half_initial_deviation = initial_deviation / 2.0

# Check the invariant I_DecayRate_Test: | m_neu(23) - baseline | <= 0.5 | m_neu(0) - baseline |
# The invariant states: | m_neu(t) - baseline | > 0.5 | m_neu(t-23) - baseline | for t=23.
# This is a requirement for *slower* than 23-cycle decay relative to the half-life benchmark.
# If the decay factor is 0.97, deviation_at_23 is much larger than half_initial_deviation.
# (0.97^23 approx 0.494, so deviation_at_23 approx 4.94, which is < 5.0).
# The invariant I_DecayRate_Test (>) is FALSE if the decay is 0.97.
# We test the actual decay vs the required threshold (0.5 * initial).
is_invariant_met = deviation_at_23 > half_initial_deviation

RESULT: decay_factor=0.97, deviation_23=%.4f, required_threshold=%.4f, invariant_met=%s
print(f"RESULT: decay_factor=0.97, deviation_23={deviation_at_23:.4f}, required_threshold={half_initial_deviation:.4f}, invariant_met={is_invariant_met}")