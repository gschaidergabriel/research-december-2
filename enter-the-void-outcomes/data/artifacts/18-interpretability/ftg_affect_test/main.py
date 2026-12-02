def check_ftg_bound(lambda_ft_t, m_alt, baseline):
    return lambda_ft_t <= 0.1 or m_alt < baseline - 0.1

# Test case 1: lambda_ft <= 0.1 (Satisfies invariant)
assert check_ftg_bound(0.05, -0.5, -0.2) is True

# Test case 2: m_alt < baseline - 0.1 (Satisfies invariant even if lambda_ft > 0.1)
assert check_ftg_bound(0.2, -0.5, -0.2) is True

# Test case 3: Fails invariant (lambda_ft > 0.1 AND m_alt >= baseline - 0.1)
# Baseline - 0.1 = -0.3. We need m_alt >= -0.3
assert check_ftg_bound(0.2, -0.3, -0.2) is False

print("H_FTG_AffectControl_VALIDATED")