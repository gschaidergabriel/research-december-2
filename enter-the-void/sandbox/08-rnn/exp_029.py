// comment line Feedback resolves ambiguity when R_NL < tau leads to P_safe activation, not when R_NL > tau forcing P_safe. The invariant must reflect the safe projection mechanism under risk bounds.
module lab.msg.PerceptionResolution
hypothesis H_FeedbackResolution: If an ambiguous percept leads to R_NL > tau, feedback must enforce R_{t+1} = P_safe(R_t) to resolve ambiguity under the risk functional rho_alpha.
invariant I_ResolutionBound: FORALL t, if |R_NL(R_t, w_t, δ)| > tau then R_{t+1} = P_safe(R_t)
architecture {
stateAuthority daemon_
path a -> b -> c
}
fn resolve_ambiguity(R_t, E_t, w_t) {
body lines
}
promotion h_FeedbackResolution -> sandbox -> replicated -> artifact
EVIDENCE: file:grf "pi* = argmin_{pi in Pi, rho_alpha(L|P_pi)<=tau} [ E_pi[L] + lambda * rho_alpha(L|P_pi) ]"
RESULT: H_FeedbackResolution_Rejected 0.5 0.2
VERDICT: REJECTED | The invariant misstates the condition; P_safe is used when the risk constraint rho_alpha <= tau is threatened, not simply when R_NL > tau.