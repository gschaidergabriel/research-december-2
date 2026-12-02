import math, random

random.seed(42)

# Mood homeostasis: m_neu = 0.97 * m_alt + 0.03 * baseline
# Goal decay: activation *= 0.85, death threshold 0.1
# Memory decay: activation *= 0.9 per consolidation
# Claim: when goal_activation < 0.1, memory_activation(t+1) >= 0.03 * baseline

def mood_step(m_alt, baseline):
    return 0.97 * m_alt + 0.03 * baseline

def check_persistence(m_alt, baseline):
    return m_alt >= 0.03 * baseline

# Simulate daemon cycles
baseline = 1.0
m = 0.0  # start from zero mood
goal_act = 1.0
mem_act = 1.0

min_mem_ratio = float('inf')
cycles_to_goal_death = 0
goal_dead = False

for t in range(500):
    # Mood homeostasis step
    m = mood_step(m, baseline)
    
    # Goal decay
    if not goal_dead:
        goal_act *= 0.85
        if goal_act < 0.1:
            goal_dead = True
            cycles_to_goal_death = t
    
    # Memory consolidation (happens each cycle)
    mem_act *= 0.9
    
    # Check persistence condition after goal death
    if goal_dead:
        ratio = mem_act / baseline
        min_mem_ratio = min(min_mem_ratio, ratio)
        # Next cycle memory activation
        next_mem = mem_act * 0.9
        if not check_persistence(next_mem, baseline):
            print(f"FAIL at t={t}: next_mem={next_mem:.6f}, threshold={0.03*baseline:.6f}")
            break

# Theoretical minimum: after many cycles, mood approaches baseline
# Memory decays geometrically: 0.9^t
# At goal death (~14 cycles), mem_act = 0.9^14 ≈ 0.229
# After additional cycles, it keeps decaying
# The claim is that memory_activation(t+1) >= 0.03 * baseline
# 0.9^t >= 0.03 => t <= log(0.03)/log(0.9) ≈ 34 cycles after goal death

print(f"RESULT: goal_death_cycle={cycles_to_goal_death} min_mem_ratio={min_mem_ratio:.6f} threshold={0.03*baseline:.6f} claim_holds={min_mem_ratio >= 0.03}")