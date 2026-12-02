CLAYCODE
// The link between goal decay (0.85) and risk adherence (tau) is currently descriptive rather than structurally necessitated by the ECEHM framework. We must assert that goal persistence is constrained by the risk budget.
module lab.msg.GoalRiskDecay
hypothesis H_GoalRiskDecayBound: FOR ALL t, (R_t ≅ R'_t AND GoalActivation(R_t) > 0.1) IMPLIES 0.85 * GoalActivation(R_t) >= 0.1 + (tau / 100)
invariant I_FunctionalDecay: fn check_decay_bound(R_t, R'_t, goal_act) { return goal_act > 0.1 IMPLIES 0.85 * goal_act >= 0.1 + (tau / 100) }
architecture GoalRiskMonitor {
stateAuthority GoalDecayProcess
path t_start -> t_end
}
fn check_goal_risk(goal_act, tau_val) {
    if goal_act > 0.1:
        return 0.85 * goal_act >= 0.1 + (tau_val / 100)
    return True
}
promotion h_goal_risk_decay_bound -> sandbox -> replicated -> artifact
EVIDENCE: file:grf "R_{t+1} = F(R_t, E_t), with E_t ∈ M"
RESULT: H_GoalRiskDecayBound holds if tau <= 100 * (0.85*0.1 - 0.1) / (0.1 - 0.1) which implies no deterministic constraint without tighter bounds
VERDICT: REJECTED | decay is only structurally necessitated if tau influences the decay factor (0.85) in F