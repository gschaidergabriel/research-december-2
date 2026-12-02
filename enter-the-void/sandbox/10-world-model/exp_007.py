import random
import math

random.seed(42)

# Simulate states: goal_act, L_t, L_t1
# Test case 1: Condition met (Suppressed)
goal_act_1 = 0.5
l_t_1 = 10.0
l_t1_1 = 8.0  # 8.0 < 0.9 * 10.0 (9.0) -> True
result_1 = "suppressed" if goal_act_1 >= 0.1 and l_t1_1 < 0.9 * l_t_1 else "decayed"

# Test case 2: Condition failed (Decayed)
goal_act_2 = 0.5
l_t_2 = 10.0
l_t1_2 = 10.0  # 10.0 < 0.9 * 10.0 (9.0) -> False
result_2 = "suppressed" if goal_act_2 >= 0.1 and l_t1_2 < 0.9 * l_t_2 else "decayed"

# Test case 3: Goal activation too low (Decayed by default, not suppressed by loss)
goal_act_3 = 0.05
l_t_3 = 10.0
l_t1_3 = 5.0
result_3 = "suppressed" if goal_act_3 >= 0.1 and l_t1_3 < 0.9 * l_t_3 else "decayed"

# Assertions to check logic against the defined function
assert result_1 == "suppressed"
assert result_2 == "decayed"
assert result_3 == "decayed"

RESULT: Test 1: suppressed, Test 2: decayed, Test 3: decayed