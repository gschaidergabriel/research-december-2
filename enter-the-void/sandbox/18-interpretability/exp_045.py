import random
import math

random.seed(42)

# Toy parameters reflecting the claim: novelty > 0.5 and activation < 0.1
novelty = 0.6
activation = 0.05
delta = 0.1

# Toy function F for demonstration: must be smooth enough for R_NL to be small
# F(B) = B^2 (simplest smooth non-linear)
def F(B):
    return B * B

# Toy state B
B = 1.0

# Calculate R_NL: ||[F(B+delta*w)+F(B-delta*w)-2F(B)] / (2*delta^2)||
# Assume w=1 for simplicity in numerical check
w = 1.0
numerator = F(B + delta*w) + F(B - delta*w) - 2 * F(B)
denominator = 2 * delta**2
R_NL = abs(numerator / denominator)

# Test the hypothesis: (novelty > 0.5 AND activation < 0.1) IMPLIES R_NL < 1e-4
condition_met = (novelty > 0.5 and activation < 0.1)
hypothesis_holds = condition_met and (R_NL < 1e-4)

result_str = f"RESULT: Condition_Met={condition_met}, R_NL={R_NL:.6e}, Hypothesis_Holds={hypothesis_holds}"
print(result_str)