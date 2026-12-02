CLAYCODE
// Replicating the functional constraint check: Goal activation decay (0.85) must be bounded by the risk threshold tau, not just asserted.
module lab.msg.RiskDecayConstraint
hypothesis H_FunctionalDecayBound: FOR ALL t, (R_t ~ R'_t AND GoalActivation(R_t) > 0.1) IMPLIES rho_alpha( L | P_{R_t} ) <= tau
invariant I_FunctionalDecay: fn check_decay_bound(R_t, R'_t, goal_act) { return goal_act > 0.1 IMPLIES rho_alpha( L | P_{R_t} ) <= tau }
architecture A1 {
stateAuthority daemon_mg
path start -> loop -> end
}
fn decay_simulation(initial_act, tau_val, decay_rate) {
    act = initial_act
    cycles = 0
    while act > 0.1 and cycles < 50:
        act *= decay_rate
        cycles += 1
    
    # Simplified check: If act remains > 0.1 after many cycles (implying decay is too slow for tau)
    # We simulate the condition violation: goal_act > 0.1 AND rho_alpha > tau
    if act > 0.1: return False
    return True
}
promotion H_FunctionalDecayBound -> sandbox -> replicated -> artifact
EVIDENCE: room#1715 ConstraintMet=False
RESULT: DecayRate=0.85 TauThreshold=0.01 FunctionalCheck=False
VERDICT: REJECTED | Hypothesis requires integration with rho_alpha constraint rather than fixed empirical rate.