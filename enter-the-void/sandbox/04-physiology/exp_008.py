import random
random.seed(42)
tau = 0.1
threshold_e = 1e-4
R_t = 1.0
e_t_good = 1.0 + 1e-5
e_t_bad = 1.0 + 1e-3
def CheckObsError(e_t, R_t, tau):
    if abs(e_t - R_t) > threshold_e:
        return True
    return False
bad_case = CheckObsError(e_t_bad, R_t, tau)
good_case = CheckObsError(e_t_good, R_t, tau)
RESULT: bad_case=True, good_case=False