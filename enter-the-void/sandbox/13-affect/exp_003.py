import math
import random

random.seed(42)

tau = 0.1
H_norm = 0.4
rho_alpha_L = 0.05
VGP_change = 0.01

result = ""
if H_norm < 0.5 and rho_alpha_L < tau and VGP_change > 0:
    result = "EXPLORE"
elif H_norm > 0.9 and rho_alpha_L < tau:
    result = "EXPLOIT"
else:
    result = "CEASE"

print(f"RESULT: {result} H_norm={H_norm} rho_alpha={rho_alpha_L} VGP_change={VGP_change}")