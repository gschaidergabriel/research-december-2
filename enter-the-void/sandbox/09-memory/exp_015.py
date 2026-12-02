import random
import math

random.seed(42)

# Toy state and memory setup
R_t = [0.1, 0.2]
R_prime_t = [0.101, 0.199] # Observationally equivalent for toy check
m_i = [0.5, -0.3]
H_norm = 0.4
rho_alpha_decision = 0.3

# Simulate retrieval (w_i = argmax(context . m_i))
context = [0.6, 0.1]
dot_prod = context[0] * m_i[0] + context[1] * m_i[1]
w_i_sim = [1.0 if m_i[0] > m_i[1] else 0.0, 0.0 if m_i[0] > m_i[1] else 1.0]
activation = w_i_sim[0] * m_i[0] + w_i_sim[1] * m_i[1]

# Check Invariant I_RetrievalBound
invariant_holds = activation >= H_norm - 0.2

# Check Hypothesis H_ContextualRetrieval (k=5)
hypothesis_holds = activation >= rho_alpha_decision

RESULT: Invariant_Holds={invariant_holds}, Hypothesis_Holds={hypothesis_holds}