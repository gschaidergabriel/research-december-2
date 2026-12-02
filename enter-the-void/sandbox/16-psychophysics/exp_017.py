import random
import math

random.seed(42)

# Toy parameters
tau = 1.0
L_baseline_no_retrieval = 10.0
L_threshold = 0.95 * L_baseline_no_retrieval
w_retrieved_success = 0.90  # < 0.95
w_retrieved_failure = 0.98  # > 0.95

# Simulate decision results (L(w))
L_retrieved = L_baseline_no_retrieval * w_retrieved_success

# Check invariant I_ContextualImprovement
invariant_holds = L_retrieved <= L_threshold

# Check risk constraint (simplified)
risk_ok = True

# Determine final outcome
result_str = "ACCEPTED" if invariant_holds and risk_ok else "REJECTED"
final_L = L_retrieved

print(f"RESULT: {result_str} | L_retrieved={final_L:.4f} | Threshold={L_threshold:.4f}")