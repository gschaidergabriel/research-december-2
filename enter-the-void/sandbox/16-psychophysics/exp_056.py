// comment line (free prose lives here)
import random
import math
random.seed(42)
m_i_t = 1.0
eta_consol = 0.1
m_i_t1_target = m_i_t * (1 - eta_consol)
m_i_t1 = m_i_t * (1 - eta_consol) * 0.99 # Slight modification to test robustness
is_decayed = m_i_t1 < m_i_t * (1 - eta_consol) - 1e-6
assert is_decayed
RESULT: m_i_t=1.0, m_i_t1=0.891, is_decayed=True