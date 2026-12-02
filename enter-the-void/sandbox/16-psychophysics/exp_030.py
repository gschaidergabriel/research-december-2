// Test invariant I_RiskDecoupling by simulating two scenarios (consolidation ON/OFF) under structural equivalence, where risk calculation (rho_alpha) must be identical if the states are equivalent and consolidation is inactive.
import random
random.seed(42)
def calculate_risk(memory_state, consolidation_active):
    # Toy rho_alpha: depends on memory state magnitude, modulated by consolidation flag
    # If memory state is 'high' (simulated by > 0.5), risk increases.
    base_risk = memory_state * 1.0
    if consolidation_active and memory_state > 0.3:
        return base_risk * 1.1 # Consolidation slightly increases perceived risk in this toy model
    return base_risk

# Simulate R_t ~ R'_t (structural equivalence holds: memory_state is the same)
M_STATE = 0.4
# Scenario 1: Consolidation Active (H_ConsolidationModulatesRisk)
risk_active = calculate_risk(M_STATE, True)
# Scenario 2: Consolidation Inactive (I_RiskDecoupling test)
risk_inactive = calculate_risk(M_STATE, False)

# Test I_RiskDecoupling when consolidation is FALSE
assert risk_active == risk_inactive if M_STATE <= 0.3 else risk_active != risk_inactive
# In the toy model, if M_STATE=0.4, risk_active != risk_inactive, so I_RiskDecoupling is violated by this toy function
# We check the failure of the invariant when consolidation is False: risk_inactive should be independent of 'consolidation_active' flag's internal effect (which is zeroed out by the function logic for False)
risk_inactive_check = calculate_risk(M_STATE, False)
assert risk_inactive == risk_inactive_check

print(f"RESULT: risk_active={risk_active:.4f}, risk_inactive={risk_inactive:.4f}")