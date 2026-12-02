// Theory 1 is falsified if R_cong_R_prime but VGP < H_norm - 0.1. Theory 2 is falsified if S_task > 0 and VGP < H_norm - 0.1 - 1e-6.
import random
random.seed(42)
def run_test():
    R_cong_R_prime = True
    S_task = 0.5
    H_norm = 0.8
    epsilon = 1e-6
    VGP = 0.75
    T1_violation = R_cong_R_prime and VGP < (H_norm - 0.1)
    T2_violation = S_task > 0 and VGP < (H_norm - 0.1 - epsilon)
    if T1_violation:
        print(f"RESULT: T1_violation=True, S_task={S_task}, VGP={VGP}, H_norm={H_norm}")
    elif T2_violation:
        print(f"RESULT: T2_violation=True, S_task={S_task}, VGP={VGP}, H_norm={H_norm}")
    else:
        print(f"RESULT: T1_violation=False, T2_violation=False, S_task={S_task}, VGP={VGP}, H_norm={H_norm}")

run_test()