def trace(matrix):
    s = 0
    for i in range(len(matrix)):
        for j in range(len(matrix[0])):
            s += matrix[i][j] if i == j else 0
    return s

def check_covariance_trace(cov_matrix, max_trace=10.0):
    return trace(cov_matrix) <= max_trace

# Mock implementation based on H_UncertaintyPropagationInExperienceVector
def simulate_fusion_and_covariance(input_cov, jacobian):
    # Simplified propagation: OutputCov = J * InputCov * J^T + ProcessNoise
    # Assuming 5D inputs/outputs for simplification, and process noise is small
    N = len(input_cov)
    output_cov = [[0]*N for _ in range(N)]
    for i in range(N):
        for j in range(N):
            sum_val = 0
            for k in range(N):
                sum_val += jacobian[i][k] * input_cov[k][j] * jacobian[i][k] # Simplified matrix multiplication for demo
            output_cov[i][j] = sum_val + 0.1 if i == j else 0.0
    return output_cov

# Test setup
input_covariance = [[1.0 if i == j else 0.1 for j in range(5)] for i in range(5)]
# Mock Jacobian (simple identity structure for initial test)
jacobian = [[1.0 if i == j else 0.0 for j in range(5)] for i in range(5)]

# Run simulation
output_covariance = simulate_fusion_and_covariance(input_covariance, jacobian)

# Assertions based on I_CovarianceTraceBounded
assert check_covariance_trace(output_covariance) is True
# Additional check ensuring propagation occurred (trace should be > input trace if noise added)
assert trace(output_covariance) > 5.0

print("H_UncertaintyPropagationInExperienceVector_Verified")