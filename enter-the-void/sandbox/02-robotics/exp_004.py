import random
random.seed(42)
def check_causality(activation_i_t, u_t, causal_effect_dy):
    threshold = 0.1
    consolidate_condition = causal_effect_dy > threshold
    activation_i_t_plus_1 = activation_i_t * 0.9 if consolidate_condition else activation_i_t
    return activation_i_t_plus_1, consolidate_condition
activation_start = 0.5
u_input = 1.0
causal_out = 0.15
activation_end, satisfied = check_causality(activation_start, u_input, causal_out)
if satisfied:
    print(f"RESULT: {activation_end:.4f}, {satisfied}")
else:
    print(f"RESULT: {activation_end:.4f}, {satisfied}")