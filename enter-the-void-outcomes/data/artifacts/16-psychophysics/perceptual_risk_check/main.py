def Check_PerceptualConstraint(history_states):
    delta_obs = 0.1
    epsilon_rho = 0.05
    prior_rho = 1.0
    for t in history_states:
        e_t = t['e_t']
        E_t = t['E_t']
        rho_star = t['rho_alpha_star']
        if abs(e_t - E_t) > delta_obs:
            if rho_star < prior_rho + epsilon_rho:
                assert False, "Perceptual constraint violated: Rho did not increase sufficiently"
    print("Constraint_Met")