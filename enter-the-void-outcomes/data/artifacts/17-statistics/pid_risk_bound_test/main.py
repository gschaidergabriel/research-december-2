def check_risk_bound(S_task, rho_alpha_val): return S_task > 0.75 => rho_alpha_val <= tau
try:
    assert check_risk_bound(0.8, 0.1) == True
    assert check_risk_bound(0.7, 0.1) == True
    assert check_risk_bound(0.8, 0.2) == False
    print("TEST_SUCCESS")
except AssertionError:
    print("TEST_FAILURE")
