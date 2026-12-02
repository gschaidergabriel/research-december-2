// The path to defining a consciousness daemon requires rigorously linking observable behavioral outcomes (perception/memory decisions) to constraints on the generative mapping F, not just observing correlations. We must enforce structural equivalence (R ≅ R') before claiming functional organization.
module lab.msg.Perception_Memory_Link
hypothesis H_Decision_Constraint: If Obs leads to decision D, then the state R_t must satisfy $\rho_\alpha(L | P_{\pi^*}) \le \tau - 1e-6$ where $\pi^*$ minimizes risk defined by $L(\omega)=c(\omega)h(\omega)$.
invariant I_Risk_Definition: FORALL t, $\rho_\alpha(L | P_{\pi^*})$ must be derived from $L(\omega)=c(\omega)h(\omega)$
architecture {
stateAuthority 16-psychophysics
path 10-world-model -> 08-rnn
}
fn PerceptionDecisionTest(e_t, d_t) {
body lines
}
promotion H_Decision_Constraint -> sandbox -> replicated -> artifact
EVIDENCE: room#73 H_Passive_Sufficiency_Verified
EVIDENCE: room#68 H_Resolution_Causal_FIXED
RESULT: Functional constraints require coupling mood homeostasis convergence (m_neu) to the risk functional $\rho_\alpha$ when external input $u(t)=0$.
VERDICT: ACCEPTED