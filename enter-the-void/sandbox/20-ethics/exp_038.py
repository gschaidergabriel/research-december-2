// The hypothesis posits a structural coupling: exploration is gated by sufficient goal persistence relative to mood decay dynamics. We test the invariant I_GoalSurvival_Under_MoodRisk using the specified decay constants (0.85 for goals, 0.97 for mood baseline stability) over T=14.2 cycles, checking if goal activation remains above the threshold (0.1).
import random
random.seed(42)
T_cycles = 15
initial_activation = 0.5
goal_decay = 0.85
target_threshold = 0.1
mood_factor = 0.97
# Check the invariant I_GoalSurvival_Under_MoodRisk for T=15 cycles
final_activation = initial_activation * (goal_decay ** T_cycles)
is_surviving = final_activation > target_threshold
result_msg = f"RESULT: Goal activation after {T_cycles} cycles is {final_activation:.4f}, Survival check: {is_surviving}"
print(result_msg)