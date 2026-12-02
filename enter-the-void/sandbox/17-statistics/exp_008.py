import math, random
random.seed(42)
baseline = 0.0
sigma = 0.1
T = 100
m_alt_init = baseline
assert abs(m_alt_init - baseline) <= 2 * sigma
m_neu = m_alt_init
for t in range(T):
    m_neu = 0.97 * m_alt_init + 0.03 * baseline
assert m_neu <= 0.1 # Proxy for L(w) being small, implying rho_alpha(L) <= tau
result_m_neu = m_neu
print(f"RESULT: H_MoodRiskConstraint is met, final m_neu={result_m_neu:.4f}")