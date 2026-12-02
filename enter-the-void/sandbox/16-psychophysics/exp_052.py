import random
import math

random.seed(42)

# Parameters based on daemon_mg: m_neu ~ 0.97*m_alt + 0.03*baseline
baseline = 0.5
std = 0.1
decay_rate = 0.05
consolidation_threshold = 0.9 * decay_rate

# Simulate affective state m_neu and memory content m_i
m_neu_t = random.uniform(0.0, 1.0)
m_i_t_initial = 0.1 # Initial memory activation

# Simulate consolidation_rate based on m_neu_t exceeding threshold
if m_neu_t > baseline + 2*std:
    consolidation_rate = 0.95 # High consolidation
else:
    consolidation_rate = 0.01 # Low/default consolidation

# Check invariant I_AffectiveConsolidationCheck
condition = m_neu_t > baseline + 2*std
implication = consolidation_rate > consolidation_threshold
check = (not condition) or implication

assert check

RESULT: m_neu_t={:.4f} consolidation_rate={:.4f} check_passed=True".format(m_neu_t, consolidation_rate)