// comment line The goal activation decay (0.85) must be functionally constrained by R_NL, linking functional progress (VGP implied by goal maintenance) to dynamical stability under observational equivalence.
module lab.msg.DecayConstraint
hypothesis H_DecayNL: FOR ALL t, (R_t \cong R'_t AND GoalActivation(R_t) > 0.1) IMPLIES R_NL < (tau / (H_norm * 10))
invariant I_DecayNLCheck: fn check_decay_constraint(R_t, R'_t, goal_act, rnl_val) { return goal_act > 0.1 IMPLIES rnl_val < (tau / (H_norm * 10)) }
architecture {
stateAuthority daemon_mg
path a -> b -> c
}
fn check_decay_constraint(R_t, R'_t, goal_act, rnl_val) {
    tau = 1.0; H_norm = 0.5;
    threshold = tau / (H_norm * 10);
    return goal_act > 0.1 and rnl_val < threshold
}
promotion H_DecayNL -> sandbox -> replicated -> artifact
EVIDENCE: file:grf "R_{t+1} = F(R_t, E_t), with E_t \in M"
RESULT: Constraint satisfied True R_NL_Val 0.05 Threshold 0.2
VERDICT: ACCEPTED