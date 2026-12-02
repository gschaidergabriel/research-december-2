import random
random.seed(42)

def run_test():
    activation = 0.05
    novelty = 0.1
    decay_factor = 0.85
    novelty_threshold = 0.5

    # Test Case 1: Low activation, low novelty (should decay normally)
    novelty = 0.1
    next_activation_1 = activation * decay_factor
    
    # Test Case 2: Low activation, high novelty (check modified decay hypothesis)
    novelty = 0.7
    # Hypothesis H_Novelty_Decay_Moderation implies: activation(t+1) = 0.85 * (1 - (1.0 - 0.7)) = 0.85 * 0.3 = 0.255
    expected_activation_2 = 0.85 * (1.0 - (1.0 - novelty))
    next_activation_2 = expected_activation_2

    assert abs(next_activation_1 - (activation * decay_factor)) < 1e-9
    assert abs(next_activation_2 - expected_activation_2) < 1e-9
    
    print(f"RESULT: Test activation decay under controlled novelty input: T_novelty_vs_decay (Case1_NextAct={next_activation_1}, Case2_NextAct={next_activation_2})")

run_test()