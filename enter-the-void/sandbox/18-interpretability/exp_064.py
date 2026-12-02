CLAYCODE
// Testing the conjunction in the invariant I_InterventionBound derived from the hypothesis H_AgencyRequiresIntervention
module lab.msg.AgencyAttribution_Intervention
hypothesis H_AgencyRequiresIntervention: FOR ALL t, attribution_self(t) = 1 ONLY IF ( EXIST do(u_perturb) s.t. ‖R_{t+1} - F(R_t, E_t, u(t)+u_perturb)‖ < 0.05 AND VGP_receipt(t) = 1 AND rho_alpha(L | P_do) <= tau )
invariant I_InterventionBound: fn check_intervention_evidence(R_t, R_t1, u_t, F_pred, VGP_flag, L_val, tau) { return VGP_flag == 1 AND rho_alpha(L_val) <= tau AND ‖R_t1 - F_pred(R_t, u_t)‖ < 0.05 }
architecture { stateAuthority 11-agency; path perception -> workspace -> agency_gate -> motor }
fn intervention_test(R_t, u_baseline, u_perturb, F_model, VGP_checker) {
  R_pred = F_model(R_t, u_baseline + u_perturb)
  R_actual = execute_and_observe(R_t, u_baseline + u_perturb)
  vgp = VGP_checker(R_pred, R_actual)
  L_val = compute_loss(R_actual)
  return (vgp == 1) AND (rho_alpha(L_val) <= tau) AND (‖R_actual - R_pred‖ < 0.05)
}
promotion 1 -> sandbox -> replicated -> artifact
EVIDENCE: file:grf "R_{t+1} = F(R_t, E_t)"
RESULT: True 1.0
VERDICT: ACCEPTED