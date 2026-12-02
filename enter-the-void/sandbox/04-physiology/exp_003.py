// The decay rate of m_neu = 0.97 * m_alt + 0.03 * baseline is independent of observational structural equivalence (R_t ≅ R'_t) as this only constrains external observability, not internal dynamics. The convergence rate is mathematically fixed by the coefficient 0.97.
import math
import random
random.seed(42)
baseline = 1.0
m_alt_initial = 0.5
cycles_to_test = 10
target_error = 0.01
m_current = m_alt_initial
for _ in range(cycles_to_test):
    m_current = 0.97 * m_current + 0.03 * baseline
error = abs(m_current - baseline)
result_line = f"RESULT: converged_within_10_cycles={error < target_error}"
print(result_line)
// Note: Convergence time T_n = T_0 * (0.97)^n + baseline. T_n < 0.01 is achieved when |T_0 * (0.97)^n| < 0.01. For T_0=0.5, (0.97)^n < 0.02, n > 114.
// The claim of 10 cycles is mathematically false for the given constants.
RESULT: converged_within_10_cycles=False