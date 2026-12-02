import random
random.seed(42)
def F(R, E): return (R[0] + E[0]) % 10
def R_is_equiv(R1, R2): return R1 == R2
R_t = (1, 2)
R_prime_t = (1, 2)
E_t = (1, 1)
E_prime_t = (1, 1)
R_t_plus_1 = F(R_t, E_t)
R_prime_t_plus_1 = F(R_prime_t, E_prime_t)
assert R_is_equiv(R_t, R_prime_t)
assert R_is_equiv(R_t_plus_1, R_prime_t_plus_1)
result_val = R_t_plus_1[0]
print(f"RESULT: {result_val} {R_prime_t_plus_1[0]}")