import random
random.seed(42)

# Toy implementation: R_t ~ R'_t implies structural equivalence holds for the toy model
# We model m_i update deterministically based on a success condition derived from the premise.
def check_memory_gain(m_t, R_equiv, risk_ok):
    # m_i increases if the preconditions (R_t ~ R'_t and risk <= tau) are met
    if R_equiv and risk_ok:
        return m_t + 1
    return m_t

# Test parameters
m_initial = 10
R_equiv_true = True
risk_ok_true = True
R_equiv_false = False
risk_ok_false = False

# Test case 1: All preconditions met (Hypothesis predicts gain)
m_t1 = check_memory_gain(m_initial, R_equiv_true, risk_ok_true)
assert m_t1 == 11

# Test case 2: Preconditions fail (Hypothesis prediction is vacuously true, but we test non-gain)
m_t2 = check_memory_gain(m_initial, R_equiv_false, risk_ok_true)
assert m_t2 == 10

# Test case 3: Preconditions fail (another failure mode)
m_t3 = check_memory_gain(m_initial, R_equiv_true, risk_ok_false)
assert m_t3 == 10

RESULT: Test execution successful: m_t1=11, m_t2=10, m_t3=10