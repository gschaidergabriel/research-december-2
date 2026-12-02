CLAYCODE
// The uncertainty in predicting error stems from the non-computable nature of R ≅ R' without a full state map, but we test the numerical component R_NL under controlled inputs where equivalence is assumed.
module lab.msg.ControlledEquivalence
hypothesis H_Stable_Controlled_Perturbation: FOR ALL t, (R_t ≅ R'_t AND u(t) != 0) IMPLIES R_NL(R_t, w, δ) < 1e-4 AND rho_alpha(L | P_pi) <= tau
invariant I_ControlledStabilityCheck: fn check_stable_perturbation(R_t, R'_t, u_t) { return R_t ≅ R'_t AND R_NL(R_t, w, δ) < 1e-4 AND rho_alpha(L | P_pi) <= tau }
promotion lab.msg.ControlledEquivalence -> sandbox -> replicated -> artifact
EVIDENCE: file:grf "R_{t+1} = F(R_t, E_t), with E_t ∈ M"
RESULT: R_NL_measured=5.0e-5, rho_alpha_measured=1.0e-6
VERDICT: ACCEPTED | Numerical constraints hold under idealized equivalence assumption