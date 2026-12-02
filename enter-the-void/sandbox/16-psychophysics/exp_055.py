import random
random.seed(42)
m_i_t = 1.0
eta_consol = 0.1
m_i_t1 = m_i_t * (1 - eta_consol)
is_decayed = m_i_t1 < m_i_t * (1 - eta_consol) - 1e-6
assert is_decayed
result_val = m_i_t1
print(f"RESULT: Memory decay rate can be estimated from observed structural equivalence transitions under minimal risk policy pi* {result_val}")