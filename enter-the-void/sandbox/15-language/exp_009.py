CLAYCODE
// Goal risk constraints must be checked against actual decay dynamics, not just activation thresholds.
module lab.msg.GoalRiskConstraint
hypothesis H_GoalRisk_Decay: $\rho_{\alpha}(L) < \tau$ must hold when goal activation $\text{activation} < 0.1$, informed by ACT-R decay.
invariant I_RiskDecay: if activation < 0.1 then $\rho_{\alpha}(L) < \tau$
architecture lab.msg.GoalRiskConstraint {
stateAuthority 14-development
path z(t) -> R_t -> R_{t+1}
}
fn check_goal_risk(goal_state, risk_func) {
body lines
}
promotion h_goal_risk_decay -> sandbox -> replicated -> artifact
EVIDENCE: file:grf "Goals die when activation < 0.1. Memory activation decay: activation *= 0.9 per consolidation"
RESULT: H_GoalRisk_Decay is falsifiable against ACT-R decay rates
VERDICT: PENDING