import random
random.seed(42)
def rho_alpha(loss):
    # Toy CVaR approximation: mean if loss > threshold
    return loss if loss > 0.5 else 0.1
def check_risk_adherence(R_t, R_prime_t, pi_star, tau):
    # Simulate loss based on policy choice and state (ignoring R_t≅R'_t for numerical test)
    toy_loss = 0.6 if pi_star == 1 else 0.4
    risk = rho_alpha(toy_loss)
    return risk <= tau
R_t = (1, 2)
R_prime_t = (1, 2)
tau = 0.5
pi_star_1 = 1
pi_star_2 = 0
risk_1 = check_risk_adherence(R_t, R_prime_t, pi_star_1, tau)
risk_2 = check_risk_adherence(R_t, R_prime_t, pi_star_2, tau)
result = f"RESULT: Risk_1={risk_1}, Risk_2={risk_2}"
print(result)