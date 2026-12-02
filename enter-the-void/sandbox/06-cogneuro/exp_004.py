import random
random.seed(42)

# Toy parameters reflecting the risk constraint
tau = 0.5
c_omega = 0.8
h_omega_base = 0.3
# Assume R_t ≅ R'_t implies identical observable inputs to policy selection
# We simulate two internal mechanism paths (R vs R') leading to the same Obs,
# but one calculation of L leads to a higher risk.

# Policy P1 (Safe): rho_alpha(L | P1) <= tau
rho1 = 0.4
# Policy P2 (Unsafe): rho_alpha(L | P2) > tau
rho2 = 0.6

# The required pi* must satisfy the constraint
pi_star_safe = 1

# Check: Does the assumed pi* satisfy the invariant under structural equivalence?
invariant_holds = (rho1 <= tau)

result_value = rho1 if invariant_holds else rho2
print(f"RESULT: {result_value} {invariant_holds}")