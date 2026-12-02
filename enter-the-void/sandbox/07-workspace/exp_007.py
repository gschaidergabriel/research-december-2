// The selection signal in GRID/GWT is determined by the minimization of the risk-sensitive aggregate rho_alpha( L | P_pi ) subject to the catastrophic bound tau, which dictates the winning policy pi*. The signal reaches the sensor fusion (03-sensor-fusion) and cognitive neuro (06-cogneuro) modules, and the GoalDecayHalt invariant (room#609) is refined by the GoalRiskDecay hypothesis (room#616) to ensure correct signal handling, though the initial decision is overridden by the more rigorous risk constraint.
module lab.msg.RiskControlledGoalDecay
hypothesis H_RiskControlledDecay: Goal activation decay (activation *= 0.85) must be halted when the projected state R_{t+1} minimizes the ECEHM risk L(ω).
invariant I_RiskControlledDecay: For all t, if GoalActivation(t) >= 0.1 AND pi* = argmin_{pi in Pi, rho_alpha(L|P_pi)<=tau} [ E_pi[L] + lambda * rho_alpha(L|P_pi) ], then activation *= 0.85 is suppressed.
fn applyRiskCriterion(GoalActivation, E_pi_L_t_plus_1) {
body lines
}
promotion H_RiskControlledDecay -> sandbox -> replicated -> artifact
EVIDENCE: room#616 // The invariant I_RiskControlledGoalDecay incorrectly compares L(ω) at t+1 to L(ω) at t (L(ω, t)), whereas the relevant comparison f
RESULT: GoalActivation=0.5, RiskCriterionApplied=True