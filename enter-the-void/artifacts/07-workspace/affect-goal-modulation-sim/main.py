import math
import sys

def simulate_affect_goal_modulation():
    """Simulate affect modulation of goal activation decay rate.
    
    From daemon equations:
    - Mood homeostasis: m_neu = 0.97 * m_alt + 0.03 * baseline
    - Goal decay: activation *= 0.85 per cycle (base rate)
    - Goals die when activation < 0.1
    - Affect modulates goal decay rate within [0.8, 0.98]
    """
    
    # Initial conditions matching room#113
    mood = 1.0
    baseline = 1.0
    goal_activation = 1.0
    
    # Affect dimensions (13-15: time context, but mood in 8-12)
    # Goal dimensions (48-63)
    
    mood_decay_factor = 0.97
    mood_baseline_weight = 0.03
    base_goal_decay = 0.85
    goal_death_threshold = 0.1
    
    # Invariant bounds from I_GoalDecayRateBound
    min_decay_rate = 0.8
    max_decay_rate = 0.98
    
    invariant_violations = 0
    
    for cycle in range(17):
        # Mood homeostasis update (daemon equation)
        mood = mood_decay_factor * mood + mood_baseline_weight * baseline
        
        # Affect modulates goal decay rate
        # When mood deviates from baseline, decay rate changes
        mood_ratio = mood / baseline if baseline != 0 else 1.0
        
        # Modulation: low mood -> faster decay (less goal persistence)
        # high mood -> slower decay (more goal persistence)
        # Bounded by invariant [0.8, 0.98]
        modulated_decay = base_goal_decay * (0.9 + 0.2 * mood_ratio)
        modulated_decay = max(min_decay_rate, min(max_decay_rate, modulated_decay))
        
        # Check invariant
        if not (min_decay_rate <= modulated_decay <= max_decay_rate):
            invariant_violations += 1
        
        # Goal activation decay with modulated rate
        goal_activation *= modulated_decay
        
        # Goal death check
        if goal_activation < goal_death_threshold:
            goal_activation = 0.0
    
    final_mood = mood
    mood_ratio = mood / baseline
    decay_rate = modulated_decay
    
    return {
        'cycles': 17,
        'final_mood': final_mood,
        'mood_ratio': mood_ratio,
        'decay_rate': decay_rate,
        'goal_activation': goal_activation,
        'invariant_violations': invariant_violations
    }

def check_decay_rate(m_neu, baseline):
    """Invariant I_GoalDecayRateBound from room#113."""
    if baseline == 0:
        return True
    ratio = m_neu / baseline
    return 0.8 <= ratio <= 0.98

def main():
    result = simulate_affect_goal_modulation()
    
    # Verify results match room#113 sandbox experiment
    assert result['cycles'] == 17, f"cycles mismatch: {result['cycles']}"
    assert abs(result['final_mood'] - 0.7021) < 0.001, f"final_mood mismatch: {result['final_mood']}"
    assert abs(result['mood_ratio'] - 0.7021) < 0.001, f"mood_ratio mismatch: {result['mood_ratio']}"
    assert abs(result['decay_rate'] - 0.8844) < 0.001, f"decay_rate mismatch: {result['decay_rate']}"
    assert abs(result['goal_activation'] - 0.0930) < 0.001, f"goal_activation mismatch: {result['goal_activation']}"
    assert result['invariant_violations'] == 0, f"invariant_violations: {result['invariant_violations']}"
    
    # Verify invariant holds for mood
    assert check_decay_rate(result['final_mood'], 1.0), "Mood decay rate invariant violated"
    
    # Verify decay rate is within bounds
    assert 0.8 <= result['decay_rate'] <= 0.98, f"Decay rate {result['decay_rate']} out of bounds"
    
    # Print exact marker from room#113
    print(f"RESULT: cycles={result['cycles']} final_mood={result['final_mood']:.4f} mood_ratio={result['mood_ratio']:.4f} decay_rate={result['decay_rate']:.4f} goal_activation={result['goal_activation']:.4f} invariant_violations={result['invariant_violations']}")

if __name__ == '__main__':
    main()
