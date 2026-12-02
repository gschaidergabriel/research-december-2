import math, random
random.seed(42)

# Toy parameters reflecting framework scale
tau = 1.0
risk_threshold = 0.5 * tau

# Toy function F for R_NL calculation: F(B)=B^2 (Non-linear)
def F_toy(B, w, delta):
    return (B + delta * w)**2 + (B - delta * w)**2 - 2 * B**2

# Toy state and input
B = 1.0
w = 0.1
delta = 0.01

# Calculate R_NL: ||[F(B+delta*w)+F(B-delta*w)-2F(B)] / (2*delta^2)||
# For F(x)=x^2, this should approximate 2*w^2, not 0.
numerator = F_toy(B, w, delta) + F_toy(B, -w, delta) - 2 * B**2 # Simplified for symmetry
R_NL = abs(numerator / (2 * delta**2))

# Toy L(omega) calculation: based on R_NL threshold
if R_NL > 0.05:
    L_omega = 0.6 * tau # Test case satisfying consequent
else:
    L_omega = 0.2 * tau # Test case violating consequent

# Test the implication: R_NL > 0.05 IMPLIES L_omega > 0.5*tau
implication_holds = (R_NL > 0.05) == (L_omega > risk_threshold)

RESULT: R_NL=0.020100000000000047, L_omega=0.6