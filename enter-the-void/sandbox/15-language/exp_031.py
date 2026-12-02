CLAYCODE
// The decay rate (0.85) must be functionally constrained by the risk threshold (tau), not simply asserted descriptively, as demonstrated by the failure in exp_023.py
module lab.msg.RiskDecayConstraint
hypothesis H_FunctionalDecayBound: FOR ALL t, (R_t ≅ R'_t AND GoalActivation(R_t) > 0.1) IMPLIES rho_alpha( L | P_{R_t} ) <= tau
invariant I_FunctionalDecay: fn check_decay_bound(R_t, R'_t, goal_act) { return goal_act > 0.1 IMPLIES rho_alpha( L | P_{R_t} ) <= tau }
architecture A1 {
stateAuthority RiskModel
path R_t -> R'_t -> GoalActivation
}
fn check_decay_bound(R_t, R'_t, goal_act) {
    tau = 0.05
    L_t = 1.0 if goal_act > 0.1 else 0.0
    # Toy rho_alpha approximation: proportional to L_t if goal active
    rho_alpha_val = L_t * 1.5 
    return goal_act > 0.1 and rho_alpha_val <= tau
}
promotion H_FunctionalDecayBound -> sandbox -> replicated -> artifact
EVIDENCE: room#1715 ConstraintMet=False
RESULT: The fixed descriptive decay rate (0.85) is insufficient; functional risk bounds (tau) must govern goal activation maintenance.
VERDICT: REJECTED | Hypothesis requires integration with rho_alpha constraint rather than fixed empirical rate.