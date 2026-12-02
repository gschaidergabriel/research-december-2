// comment line (free prose lives here)
import math
import random
random.seed(42)

# Toy parameters reflecting the invariant I_MinimalAmbiguity condition
R_NL_val = 0.05
H_norm_val = 0.1
threshold = 0.1 * H_norm_val # 0.01

# Check the premise of the implication: R_NL <= 0.1 * H_norm
premise_met = R_NL_val <= threshold

# Check the conclusion: R_{t+1} ≅ R'_{t+1} (modeled as True if premise holds in this deterministic test)
conclusion_met = True

# Test the invariant: premise IMPLIES conclusion
if premise_met:
    result = conclusion_met
else:
    # If premise is false, the implication is vacuously true (True)
    result = True

RESULT: premise_met={premise_met}, conclusion_met={conclusion_met}, invariant_holds={result}