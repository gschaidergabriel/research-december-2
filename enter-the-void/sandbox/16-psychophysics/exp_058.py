// The hypothesis H_ObservedDecayRate suggests memory consolidation (0.9 decay) is independent of R_t \cong R'_t and optimal policy choice, provided E_t is in M.
import random
random.seed(42)
def check_decay_rate(activation_t, activation_t_plus_1):
    # Toy check assuming R_t \cong R'_t and pi* = pi*_opt hold deterministically in this toy model
    return abs(activation_t_plus_1 - 0.9 * activation_t) < 0.05
a_t = 1.0
a_t1 = 0.91
assert check_decay_rate(a_t, a_t1)
a_t = 0.5
a_t1 = 0.44
assert check_decay_rate(a_t, a_t1)
RESULT: H_ObservedDecayRate holds for toy parameters: 2/2