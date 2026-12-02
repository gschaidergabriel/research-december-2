import random
random.seed(42)
def check_isomorphism(R_t, R_prime_t, Obs_map):
    # Toy state representation: simple observable map
    if len(R_t) != len(R_prime_t): return False
    for key in Obs_map:
        if R_t.get(key) != R_prime_t.get(key): return False
    return True

R1 = {'a': 1, 'b': 2}
R2 = {'b': 2, 'a': 1}
Obs = {'a': 1, 'b': 2}
assert check_isomorphism(R1, R2, Obs) == True
result = check_isomorphism(R1, {'a': 1, 'b': 3}, Obs)
print(f"RESULT: {result} for R1 and R' on Obs")