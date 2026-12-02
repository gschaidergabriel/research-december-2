// task: design a perception task where memory encoding (m_i) is dependent on immediate affective state (m_neu) to read off memory consolidation efficiency.
import random
import math
random.seed(42)

def run_simulation():
    baseline = 0.5
    std = 0.1
    decay_rate = 0.9
    
    # Simulate affective state m_neu and memory content m_i
    m_neu_t = random.uniform(0.0, 1.0)
    m_i_t_initial = 1.0
    
    # Assume high arousal leads to increased consolidation rate
    consolidation_rate = 0.5
    if m_neu_t > baseline + 2*std:
        consolidation_rate = 0.95 # High consolidation if affective state is high
        
    # Check hypothesis implication: (m_neu > threshold) IMPLIES (rate > 0.9*decay)
    condition_met = m_neu_t > baseline + 2*std
    implication_holds = not condition_met or (consolidation_rate > 0.9 * decay_rate)
    
    # Simulate memory decay (if not consolidated)
    m_i_t_final = m_i_t_initial * (1.0 - consolidation_rate) * (1.0 - decay_rate * (1 - (1.0 if condition_met else 0)))
    
    result = (m_neu_t, consolidation_rate, implication_holds)
    print(f"RESULT: {result[0]:.3f} {result[1]:.3f} {result[2]}")

run_simulation()