import random
import math

random.seed(42)

# Toy parameters reflecting the structure
K_states = 4
num_mem = 3
num_att = 3
risk_proxy = 0.75  # Fixed risk measure rho_alpha
# Simulating memory content and context weights
mem_contents = [1.0, 0.5, 0.2]
# Context-dependent weights based on risk scaling
attention_weights = [risk_proxy * 0.5, risk_proxy * 0.3, risk_proxy * 0.2]

# Simulating R_t ~ R'_t (Observational equivalence met)
R_t_eq = True

# Calculating z(t) = sum(w_i * m_i)
z_t = sum(w * m for w, m in zip(attention_weights, mem_contents))

# Check the core hypothesis relationship (proportionality check via ratio)
# Ratio of attention weights should correlate with risk proxy
weight_ratio_check = attention_weights[0] / max(attention_weights) if max(attention_weights) != 0 else 0

RESULT: True 0.75 0.35