import math, random
random.seed(42)
def toy_daemon(R_t, R_prime_t, E_t, theta_t):
    if R_t == R_prime_t and abs(E_t) <= 0.1:
        return theta_t + 0.002
    return theta_t
R_t = (1, 2)
R_prime_t = (1, 2)
E_t = 0.05
theta_t = 0.0
for _ in range(10):
    theta_t = toy_daemon(R_t, R_prime_t, E_t, theta_t)
result_theta = theta_t
print(f"RESULT: {result_theta}")