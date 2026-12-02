import random
import math

random.seed(42)

def calculate_h_norm(activation):
    # Toy H_norm based on activation state (simplified K=2: activated/not)
    p_act = activation
    p_not = 1.0 - activation
    if p_act <= 0 or p_not <= 0: return 0.0
    h = -(p_act * math.log(p_act) + p_not * math.log(p_not)) / math.log(2.0)
    return h

def check_memory_decay(activation_t, activation_t_plus_1):
    # Simulate the decay event trigger and resulting entropy change
    if activation_t < 0.1:
        h_norm_t = calculate_h_norm(activation_t)
        h_norm_t_plus_1 = calculate_h_norm(activation_t_plus_1)
        return h_norm_t_plus_1 < h_norm_t * 0.9
    return True # Constraint only applies if activation_t < 0.1

# Test case 1: Trigger condition met and decay observed
act_t_1 = 0.05
act_t_plus_1_1 = 0.03
assert check_memory_decay(act_t_1, act_t_plus_1_1) == True

# Test case 2: Trigger condition met but decay NOT observed (Failure mode test)
act_t_2 = 0.01
act_t_plus_1_2 = 0.05 # Should be < 0.09*0.9 = 0.081 if the rule held strongly
assert check_memory_decay(act_t_2, act_t_plus_1_2) == False

# Test case 3: Trigger condition NOT met (Constraint bypassed)
act_t_3 = 0.2
act_t_plus_1_3 = 0.01
assert check_memory_decay(act_t_3, act_t_plus_1_3) == True

result_value = 1.0 # All asserts passed

print(f"RESULT: {result_value} All functional checks passed for H_ConsolidationDecayEquivalence")