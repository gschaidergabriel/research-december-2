def is_structurally_equivalent(R_t, R_phys): return R_t == R_phys and len(R_t) == len(R_phys)

def calculate_rnl(R_t, u_t, delta): 
    # Simplified R_NL approximation for testing:
    # R_NL is 0 if R_t is simple/linear, > 0.02 if complex/nonlinear beyond tolerance
    if R_t[0] > 0.5: return 0.03
    return 0.01

def check_body_equivalence(R_t, R_phys):
    return is_structurally_equivalent(R_t, R_phys) or (sum(R_t) < 0.1 and calculate_rnl(R_t, [0.1], 0.01) < 0.02)

def test_h_body_model_primacy():
    # Case 1: Structurally equivalent (Primacy satisfied)
    R_t_phys = [0.1, 0.2] 
    R_t_equiv = [0.1, 0.2]
    assert check_body_equivalence(R_t_equiv, R_t_phys) and calculate_rnl(R_t_equiv, [0.1], 0.01) < 0.02
    
    # Case 2: Not equivalent, but low entropy/low R_NL (Invariant satisfied by fallback)
    R_t_low = [0.01, 0.01] 
    R_t_phys = [0.5, 0.5] # Not equivalent
    assert check_body_equivalence(R_t_low, R_t_phys)
    
    # Case 3: Fails both conditions (Should fail the invariant/hypothesis implication)
    R_t_fail = [0.5, 0.5] 
    R_t_phys = [0.1, 0.2] 
    assert not check_body_equivalence(R_t_fail, R_t_phys)

if __name__ == '__main__':
    try:
        test_h_body_model_primacy()
        print("H_BODY_MODEL_PRIMACY_SUCCESS")
    except AssertionError:
        print("H_BODY_MODEL_PRIMACY_FAILURE")