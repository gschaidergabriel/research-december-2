import math, random
random.seed(42)
def update_memory(activation):
    if activation < 0.1:
        return 0.0
    else:
        return activation * 0.85
activation_start = 0.5
vgp_old = 0.5
for i in range(10):
    new_activation = update_memory(activation_start)
    if new_activation == 0.0 and activation_start >= 0.1:
        assert False, "VGP threshold violated"
    activation_start = new_activation
    if new_activation == 0.0:
        vgp_old = 0.0
    else:
        vgp_old = activation_start * 0.85 # Simplified VGP update based on decay rule
print(f"RESULT: Final activation {activation_start:.4f} final_vgp {vgp_old:.4f}")