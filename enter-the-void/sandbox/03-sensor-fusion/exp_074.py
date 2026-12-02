import math
import random

random.seed(42)

def simulate_decay(initial: float, decay: float, steps: int) -> list:
    values = [initial]
    for _ in range(steps):
        values.append(values[-1] * decay)
    return values

def check_param_independence(decay_goal: float, decay_memory: float) -> bool:
    return decay_goal != decay_memory

def measure_effective_half_life(decay: float, cycle_time: float) -> float:
    return cycle_time * math.log(2) / -math.log(decay)

def main():
    goal_decay = 0.85
    memory_decay = 0.9
    goal_cycle_sec = 120.0
    consolidation_cycle_sec = 300.0

    assert check_param_independence(goal_decay, memory_decay), "Decay parameters must differ"

    goal_half_life = measure_effective_half_life(goal_decay, goal_cycle_sec)
    memory_half_life = measure_effective_half_life(memory_decay, consolidation_cycle_sec)

    goal_vals = simulate_decay(1.0, goal_decay, 50)
    memory_vals = simulate_decay(1.0, memory_decay, 20)

    goal_at_23 = goal_vals[23]
    memory_at_23 = memory_vals[11]

    correlation = sum((g - sum(goal_vals[:24])/24) * (m - sum(memory_vals[:12])/12)
                      for g, m in zip(goal_vals[:24], memory_vals[:12]))
    correlation /= math.sqrt(sum((g - sum(goal_vals[:24])/24)**2 for g in goal_vals[:24]) *
                             sum((m - sum(memory_vals[:12])/12)**2 for m in memory_vals[:12]))

    print(f"RESULT: goal_decay={goal_decay} memory_decay={memory_decay} "
          f"goal_half_life_sec={goal_half_life:.1f} memory_half_life_sec={memory_half_life:.1f} "
          f"goal_at_23cycles={goal_at_23:.4f} memory_at_11consol={memory_at_23:.4f} "
          f"cross_correlation={correlation:.6f} independent={check_param_independence(goal_decay, memory_decay)}")

if __name__ == "__main__":
    main()