// comment line (free prose lives here)
import math
import random
random.seed(42)

# Toy parameters reflecting high uncertainty
K = 8  # Number of possible states
threshold_0_8 = 0.8
# Max uncertainty H_norm = 1.0 (since log2(8)/log2(8) = 1.0)
# Target high uncertainty: H_norm close to 1.0

def calculate_H_norm(probs):
    if sum(probs) == 0: return 0.0
    H = -sum([p * math.log2(p) for p in probs if p > 0])
    return H / math.log2(K)

# Simulate high uncertainty state E_t (uniform distribution)
E_t_probs = [1/K] * K
uncertainty = calculate_H_norm(E_t_probs)

# Simulate system prediction logic (I_SelfModel)
def predict_error(uncertainty):
    if uncertainty > threshold_0_8:
        # High uncertainty mandates deliberate observation choice (Obs)
        return "ErrorPrediction"
    return "NominalPrediction"

prediction = predict_error(uncertainty)

# Test execution: Should result in ErrorPrediction given E_t is uniform (H_norm=1.0)
assert prediction == "ErrorPrediction"

# Result reflects the calibration check when H(E_t) approaches log2(K)
RESULT: prediction=ErrorPrediction, uncertainty=1.0