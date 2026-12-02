// Demonstrating R_NL behavior in a simple linear-plus-noise system (toy loop)
import random
random.seed(42)
def F(R, w, delta): return 2*R + w*delta
def R_NL(R, w, delta): return abs(2*delta*delta / 2) # Simplified residual for affine F(R)=2R+w*delta, Q=0, but measuring residual proxy
R = 1.0
delta = 0.1
w = 0.5
epsilon = 1e-3
T = 50
limit_cycle_detected = False
for t in range(T):
    R_next = F(R, w, delta)
    residual = R_NL(R, w, delta)
    if residual > epsilon:
        pass # Compensation is failing or R_NL definition requires nonlinearity
    R = R_next
    if t > 10 and abs(R-R_next) < 1e-9: # Simple cycle detection
        limit_cycle_detected = True
if not limit_cycle_detected and abs(R_NL(R, w, delta)) < epsilon:
    result_val = f"Success: R_NL={R_NL(R,w,delta):.2e}, Cycle={limit_cycle_detected}"
else:
    result_val = f"Failure: R_NL={R_NL(R,w,delta):.2e}, Cycle={limit_cycle_detected}"
print(f"RESULT: {result_val}")