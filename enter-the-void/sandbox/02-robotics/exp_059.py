import random
random.seed(42)
# comment line Simulating 20 cycles showing mood stabilization (m_neu) dominates goal decay (activation < 0.1)
# Toy system: Mood homeostasis (m_neu) drives state stabilization R_t+1 = R_decay_safe
# Goal activation decays to zero if below 0.1 (activation *= 0.85)
# Mood update: m_neu = 0.97 * m_alt + 0.03 * baseline (baseline=0)
baseline = 0.0
m_alt = 0.5 # Initial alt mood
goal_activation = 0.5 # Initial goal activation
cycles = 20
for t in range(cycles):
    if goal_activation < 0.1:
        # Goal decay continues but stabilization (m_neu towards baseline) is prioritized
        goal_activation *= 0.85
        m_neu = 0.97 * m_alt + 0.03 * baseline
        # State stabilizes towards R_decay_safe if mood is near baseline
        if abs(m_neu) < 0.1:
            break # Stabilization achieved
    else:
        # Normal progression (simplified)
        goal_activation *= 0.85
        m_neu = 0.97 * m_alt + 0.03 * baseline
        if abs(m_neu) < 0.1:
            break
    m_alt = m_neu # Simple feedback loop for alt mood

RESULT: Final cycle %d, final_goal_activation %f, final_m_neu %f