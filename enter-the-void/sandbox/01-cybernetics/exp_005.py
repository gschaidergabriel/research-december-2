import random
import math

random.seed(42)

# Define parameters based on framework (Toy values)
tau = 10.0
delta = 0.1
w = [0.5] # Toy perturbation vector
B = [1.0] # Toy state B
# Toy Generative Map F(B) = B + w (Linear for simple residual calc)
def F(b):
    return [b[0] + w[0]]

# Calculate R_NL: ‖[F(B+δw)+F(B−δw)−2F(B)] / (2δ²)‖
B_plus = [B[0] + delta*w[0]]
B_minus = [B[0] - delta*w[0]]
F_plus = F(B_plus)
F_minus = F(B_minus)
F_B = F(B)

numerator = [F_plus[0] + F_minus[0] - 2*F_B[0]]
denominator = 2 * delta**2
R_NL = abs(numerator[0] / denominator)

# Check hypothesis condition: R_NL < (1/10) * tau
threshold = 0.1 * tau
is_compensated = R_NL < threshold

result_string = f"R_NL={R_NL:.4f}, Tau={tau}, Threshold={threshold:.4f}, Compensated={is_compensated}"
print(f"RESULT: {result_string}")