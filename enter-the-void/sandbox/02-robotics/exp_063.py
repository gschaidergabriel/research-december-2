import random
import math

random.seed(42)

def F(r, e):
    """Generative mapping: simple nonlinear dynamics."""
    return [(r[i] + e[i] * 0.5 + 0.1 * math.sin(r[i])) for i in range(len(r))]

def structural_equiv(r1, r2, tol=1e-6):
    """Check observational structural equivalence: isomorphic informational organization."""
    if len(r1) != len(r2):
        return False
    return all(abs(a - b) < tol for a, b in zip(r1, r2))

def check_structural_equiv_closure(r_t, r_t_prime, e_t):
    r_t_next = F(r_t, e_t)
    r_t_prime_next = F(r_t_prime, e_t)
    diff = math.sqrt(sum((a - b) ** 2 for a, b in zip(r_t_next, r_t_prime_next)))
    return diff < 1e-6, diff

dim = 8
r_t = [random.uniform(-1, 1) for _ in range(dim)]
r_t_prime = [x + random.uniform(-1e-7, 1e-7) for x in r_t]
e_t = [random.uniform(-0.5, 0.5) for _ in range(dim)]

equiv = structural_equiv(r_t, r_t_prime)
preserved, diff = check_structural_equiv_closure(r_t, r_t_prime, e_t)

print(f"RESULT: equiv={equiv} preserved={preserved} diff={diff:.2e}")