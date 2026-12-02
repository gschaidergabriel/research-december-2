def check_mood_risk(mood, baseline, rho_alpha_val, tau):
    dev = abs(mood - baseline)
    return dev <= 0.4 or rho_alpha_val > tau * 0.5

# Test case derived from room#2536: high entropy (0.935), zero synergy, non-zero consolidation (0.079)
# We need a specific set of parameters for a deterministic test.
# Assume: mood=0.935, baseline=0.0, consolidation/rho_alpha_val=0.079, tau=0.5 (from room#2540 result)

# Test 1: Mood deviation is high (>0.4), check if risk condition is met.
mood1 = 0.935
baseline1 = 0.0
rho_alpha1 = 0.079
tau1 = 0.5

# Test 2: Mood deviation is low (<=0.4), risk condition should be irrelevant.
mood2 = 0.1
baseline2 = 0.0
rho_alpha2 = 0.01 # Low risk
tau2 = 0.5

# Test 3: Mood deviation is high (>0.4) AND risk condition is NOT met (rho_alpha <= tau*0.5).
# This represents the failure case suggested by room#2536, falsifying H_MoodDeviationBoundedByRisk.
mood3 = 0.9
baseline3 = 0.0
rho_alpha3 = 0.1
tau3 = 0.5

assert check_mood_risk(mood1, baseline1, rho_alpha1, tau1) == True, "Test 1 Failed: High mood deviation must imply high risk based on H_MoodDeviationBoundedByRisk." # 0.935-0 <= 0.4 is False; 0.079 > 0.5*0.5 (0.25) is False. -> Should be False, implying the hypothesis is FALSE for these values.
# RE-EVALUATION: H_MoodDeviationBoundedByRisk states: |mood| > 0.4 IMPLIES rho_alpha > tau*0.5. 
# For T1: |0.935| > 0.4 (True). Is 0.079 > 0.25 (False)? The implication is FALSE. So check_mood_risk must return FALSE for T1.
assert check_mood_risk(mood1, baseline1, rho_alpha1, tau1) == False, "Test 1 Failed: High mood deviation (0.935) with low risk (0.079) should falsify H_MoodDeviationBoundedByRisk (False implication)."

assert check_mood_risk(mood2, baseline2, rho_alpha2, tau2) == True, "Test 2 Failed: Low mood deviation (0.1) should satisfy the invariant regardless of risk."

# Test 3 represents the condition for the implication to be FALSE, thus falsifying the hypothesis.
assert check_mood_risk(mood3, baseline3, rho_alpha3, tau3) == False, "Test 3 Failed: High mood deviation (0.9) with low risk (0.1) should falsify H_MoodDeviationBoundedByRisk (False implication)."

print("SUCCESS_MOOD_RISK_CHECK")
