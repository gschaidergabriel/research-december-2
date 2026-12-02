def check_isomorphism(R_t, R_prime_t, Obs):
    # Simplified isomorphism check: check if basic observable sets match
    return len(R_t) == len(R_prime_t) and all(obs in R_t for obs in Obs) and all(obs in R_prime_t for obs in Obs)

def run_test():
    # Simplified realizations and observation sets
    R_t = [1, 2, 3]
    R_prime_t = [3, 1, 2] # Structurally equivalent via permutation
    Obs = [1, 2]
    
    # Test case 1: Structurally equivalent (should pass based on minimal definition)
    assert check_isomorphism(R_t, R_prime_t, Obs) == True
    
    # Test case 2: Different size (should fail)
    R_t_diff = [1, 2]
    assert check_isomorphism(R_t_diff, R_prime_t, Obs) == False
    
    print("TEST_SUCCESS")

if __name__ == "__main__":
    run_test()