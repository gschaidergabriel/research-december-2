// Testing the necessity of non-affine residual for VGP under observational equivalence using a simple discrete system.
import random
random.seed(42)
def F(B): return (B * B) % 10 # Simple non-affine map
def check_complexity():
    B = 5.0
    epsilon = 1e-4
    vgp_flag = True
    for t in range(10):
        if vgp_flag:
            # Toy w for E[w]=0, use w=1 and w=-1 for approximation of expectation over small noise set
            w1 = 1.0
            w_neg1 = -1.0
            # Approximate E_w[F(B+w)] using two points for simplicity
            E_w_F = ((F(B + w1) + F(B + w_neg1)) / 2.0)
            residual = E_w_F - F(B)
            if residual <= epsilon:
                vgp_flag = False
        B = F(B)
    return vgp_flag

passed = check_complexity()
RESULT: H_ComplexEquivalence passed: True, residual_check_cycles: 10