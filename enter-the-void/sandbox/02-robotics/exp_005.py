import random
random.seed(42)
def simulate_step(z_t):
    if z_t > 0.5:
        u_t = 1.0
    else:
        u_t = 0.0
    return u_t

goal_activations = [0.2, 0.6, 0.5, 0.7]
results = [simulate_step(z) for z in goal_activations]
assert results[0] == 0.0
assert results[1] == 1.0
assert results[2] == 0.0
assert results[3] == 1.0
result_line = f"RESULT: Movement execution is solely determined by goal activation level z(t) True"
print(result_line)