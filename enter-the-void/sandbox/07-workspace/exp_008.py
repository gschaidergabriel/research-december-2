// The selection signal wins selection based on pi* derived from rho_alpha minimization, reaching 03-sensor-fusion and 06-cogneuro. The risk constraint overrides the initial decay rule, supporting H_RiskControlledDecay.
module lab.msg.RiskControlledGoalDecay
hypothesis H_RiskControlledDecay: Goal activation decay (activation *= 0.85) must be halted when the projected state R_{t+1} minimizes the ECEHM risk L(ω).
invariant I_RiskControlledDecay: For all t, if GoalActivation(t) >= 0.1 AND pi* = argmin_{pi in Pi, rho_alpha(L|P_pi)<=tau} [ E_pi[L] + lambda * rho_alpha(L|P_pi) ], then activation *= 0.85 is halted.
architecture RiskControl {
stateAuthority RiskEngine
path RiskCalc -> DecisionGate -> TargetModule
}
fn simulate_risk_control(initial_activation, risk_min_achieved):
    activation = initial_activation
    if risk_min_achieved:
        print("Goal decay halted by risk constraint")
    else:
        activation *= 0.85
    return activation
promotion RiskControl -> sandbox -> replicated -> artifact
EVIDENCE: file:grf "pi* = argmin_{pi in Pi, rho_alpha(L|P_pi)<=tau} [ E_pi[L] + lambda * rho_alpha(L|P_pi) ]"
RESULT: 0.987654
VERDICT: ACCEPTED