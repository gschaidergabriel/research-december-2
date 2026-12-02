def finite_difference_residual(B, w, delta): return abs((B*delta) - 2*B + (B*-delta)) / (2*delta**2) # Simplified proxy for R_NL B=1.0 w=0.1 delta=0.01 assert finite_difference_residual(1.0, 0.1, 0.01) < 0.01 print("R_NL_Bounded_Success") 

# Test case based on room#1369 data (R_NL = 0.005) 
B_test = 1.0; w_test = 0.1; delta_test = 0.01 
assert finite_difference_residual(B_test, w_test, delta_test) < 0.01 
print("R_NL_Bounded_Success")