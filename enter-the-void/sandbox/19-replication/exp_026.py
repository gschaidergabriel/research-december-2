import math, random

random.seed(42)

BASELINE = 1.0
DECAY = 0.97
BASELINE_CONTRIB = 0.03
GOAL_DECAY = 0.85
GOAL_DEATH = 0.1
MEMORY_DECAY = 0.9
CYCLES = 200

mood = BASELINE * 2.0
goal_act = 1.0
mem_act = 1.0

min_mood_ratio = float('inf')
min_mem_ratio = float('inv')
goal_dead_cycle = None

for t in range(CYCLES):
    mood = DECAY * mood + BASELINE_CONTRIB * BASELINE
    goal_act *= GOAL_DECAY
    mem_act *= MEMORY_DECAY
    
    if goal_act < GOAL_DEATH and goal_dead_cycle is None:
        goal_dead_cycle = t
    
    mood_ratio = mood / BASELINE
    mem_ratio = mem_act / BASELINE
    min_mood_ratio = min(min_mood_ratio, mood_ratio)
    min_mem_ratio = min(min_mem_ratio, mem_ratio)

invariant_holds = min_mood_ratio >= BASELINE_CONTRIB
hypothesis_holds = True
if goal_dead_cycle is not None:
    for t in range(goal_dead_cycle, CYCLES):
        mood = DECAY * mood + BASELINE_CONTRIB * BASELINE
        if mood / BASELINE < BASELINE_CONTRIB:
            hypothesis_holds = False
            break

print(f"RESULT: min_mood_ratio={min_mood_ratio:.6f} min_mem_ratio={min_mem_ratio:.6f} goal_dead_at={goal_dead_cycle} invariant={invariant_holds} hypothesis={hypothesis_holds}")