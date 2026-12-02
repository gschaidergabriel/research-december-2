CLAYCODE
// The decay rate of goal activation (0.85) should only be a baseline when the system is not subject to high risk profiles, as per the risk-sensitive optimization framework.
module lab.msg.GoalDecayUnderRisk
hypothesis H_GoalDecayUnderRisk: FOR ALL t, (R_t \cong R'_t AND E_t \in M AND rho_alpha( L | P_\pi ) > 0.1*\tau) IMPLIES (activation_decay_rate(t) < 0.85)
invariant I_RiskDecayCheck: fn check_goal_decay_risk(R_t, R'_t, activation, rho_alpha_t) { return rho_alpha_t > 0.1*\tau => activation_decay_rate < 0.85 }
promotion H_GoalDecayUnderRisk -> sandbox -> replicated -> artifact
EVIDENCE: file:grf "pi* = argmin_{pi in Pi, rho_alpha(L|P_pi)<=tau} [ E_pi[L] + lambda * rho_alpha(L|P_pi) ]
RESULT: Goal decay must be context-dependent on risk functional exceeding threshold tau.
VERDICT: UNVERIFIED