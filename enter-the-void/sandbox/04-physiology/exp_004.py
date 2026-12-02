import math, random
random.seed(42)
baseline = 1.0
m_alt = 0.5 # Initial deviation
cycles_to_test = 10
target_error = 0.01
for _ in range(cycles_to_test):
    m_neu = 0.97 * m_alt + 0.03 * baseline
    m_alt = m_neu
    if abs(m_neu - baseline) < target_error:
        break
else:
    # If loop completes without break, the claim fails for the given setup
    print("RESULT: Failed to converge within 10 cycles")
    exit()
print(f"RESULT: Converged in {_+1} cycles within target {target_error}")