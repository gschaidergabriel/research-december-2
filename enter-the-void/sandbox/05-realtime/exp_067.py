import random
import math

random.seed(42)

def simulate_goal_decay(initial=1.0, rate=0.85, cycles=100):
    a = initial
    for _ in range(cycles):
        a *= rate
    return a

def simulate_mood_homeostasis(initial=1.0, baseline=0.0, rate=0.97, cycles=100):
    m = initial
    for _ in range(cycles):
        m = rate * m + (1 - rate) * baseline
    return m

def test_independence():
    base_goal = simulate_goal_decay()
    base_mood = simulate_mood_homeostasis()
    
    goal_var = simulate_goal_decay(rate=0.80)
    mood_same = simulate_mood_homeostasis()
    assert abs(mood_same - base_mood) < 1e-10, "Goal rate change affected mood"
    
    mood_var = simulate_mood_homeostasis(rate=0.90)
    goal_same = simulate_goal_decay()
    assert abs(goal_same - base_goal) < 1e-10, "Mood rate change affected goal"
    
    coupled_goal = simulate_goal_decay(rate=0.85)
    coupled_mood = simulate_mood_homeostasis(rate=0.97)
    
    return base_goal, base_mood, goal_var, mood_var, coupled_goal, coupled_mood

bg, bm, gv, mv, cg, cm = test_independence()
print(f"RESULT: goal_base={bg:.6e} mood_base={bm:.6e} goal_var_rate={gv:.6e} mood_var_rate={mv:.6e} coupled_goal={cg:.6e} coupled_mood={cm:.6e}")