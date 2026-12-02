import math, random
random.seed(42)

# Define a quadratic function F(x) = Ax + Q(x,x) + b. Let A=1, Q(w,w)=0.5*w^2, b=0.
def F(x, w_val):
    return x + 0.5 * w_val * w_val

# Setup parameters
B = 10.0
w = 2.0
delta = 0.1
trials = 100
tolerance = 1e-6

# Expected term from the paper (before norm/factor of 1/2d^2) is Q(w,w) = 0.5*w^2
expected_Q = 0.5 * w * w

# Calculate R_NL = ||[F(B+delta*w)+F(B-delta*w)-2F(B)] / (2*delta^2)||
# Since we defined F to have no other complexity, the expression inside the norm should equal Q(w,w)
# as stated by the evidence.
def calculate_R_NL(B, w, delta):
    f_plus = F(B, delta*w)
    f_minus = F(B, -delta*w)
    f_B = F(B, 0)
    numerator = f_plus + f_minus - 2 * f_B
    denominator = 2 * delta**2
    return abs(numerator / denominator) # Using abs as the result is a magnitude norm

# Test execution
errors = []
for _ in range(trials):
    r_nl = calculate_R_NL(B, w, delta)
    # Check if R_NL is close to the expected Q(w,w) = 0.5*w^2
    if abs(r_nl - expected_Q) > tolerance:
        errors.append(r_nl)

# Determine final result
avg_r_nl = sum(calculate_R_NL(B, w, delta) for _ in range(trials)) / trials
result_line = f"RESULT: {avg_r_nl:.8f} {expected_Q:.8f}"
print(result_line)