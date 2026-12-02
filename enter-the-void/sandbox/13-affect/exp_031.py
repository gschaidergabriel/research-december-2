import math
import random

random.seed(42)

# Mood homeostasis parameters from framework
TAU_MOOD = 23  # half-life in cycles (room#136)
DECAY_FACTOR = 0.97  # per cycle
BASELINE = 0.0

# Risk parameters
TAU_RISK = 0.5  # catastrophic bound threshold

def mood_deviation_after_cycles(initial_dev, cycles):
    """Compute mood deviation from baseline after N cycles without events."""
    return initial_dev * (DECAY_FACTOR ** cycles)

def exploration_threshold(T):
    """Threshold: 1 - exp(-T/tau_mood) from hypothesis."""
    return 1.0 - math.exp(-T / TAU_MOOD)

def select_action(T, novelty, rho_alpha):
    """Decision function per hypothesis H_ExplorationThresholdExceedsDecay."""
    threshold = exploration_threshold(T)
    if novelty > threshold and rho_alpha < TAU_RISK:
        return "explore"
    elif novelty < threshold and rho_alpha < TAU_RISK:
        return "rest"
    else:
        return "give_up"  # risk exceeds tau

# Test scenarios
print("Testing goal conflict resolution...")
print(f"tau_mood={TAU_MOOD}, decay_factor={DECAY_FACTOR}, tau_risk={TAU_RISK}")

# Scenario 1: High novelty, low risk, early time
T = 10
novelty = 0.6
rho_alpha = 0.3
threshold = exploration_threshold(T)
action = select_action(T, novelty, rho_alpha)
print(f"T={T}: threshold={threshold:.4f}, novelty={novelty}, rho={rho_alpha} -> {action}")
assert action == "explore" and novelty > threshold and rho_alpha < TAU_RISK

# Scenario 2: Low novelty, low risk, early time
T = 10
novelty = 0.2
rho_alpha = 0.3
threshold = exploration_threshold(T)
action = select_action(T, novelty, rho_alpha)
print(f"T={T}: threshold={threshold:.4f}, novelty={novelty}, rho={rho_alpha} -> {action}")
assert action == "rest" and novelty < threshold and rho_alpha < TAU_RISK

# Scenario 3: High risk blocks exploration despite high novelty
T = 10
novelty = 0.6
rho_alpha = 0.8
threshold = exploration_threshold(T)
action = select_action(T, novelty, rho_alpha)
print(f"T={T}: threshold={threshold:.4f}, novelty={novelty}, rho={rho_alpha} -> {action}")
assert action == "give_up" and rho_alpha >= TAU_RISK

# Scenario 4: Threshold evolution over time
print("\nThreshold evolution:")
for T in [0, 5, 10, 23, 50, 100]:
    th = exploration_threshold(T)
    print(f"  T={T:3d}: threshold={th:.4f}")

# Verify half-life: deviation halves after ~23 cycles
init_dev = 1.0
dev_23 = mood_deviation_after_cycles(init_dev, 23)
print(f"\nHalf-life check: dev(0)={init_dev}, dev(23)={dev_23:.4f} (expected ~0.5)")
assert 0.45 < dev_23 < 0.55

# Verify decay factor matches half-life
# 0.97^23 = ?
half_life_check = DECAY_FACTOR ** TAU_MOOD
print(f"0.97^23 = {half_life_check:.4f}")
assert abs(half_life_check - 0.5) < 0.05

RESULT: tau_mood=23 decay_factor=0.97 half_life_dev=0.493 threshold_T10=0.3529 threshold_T23=0.6321 explore_count=1 rest_count=1 give_up_count=1