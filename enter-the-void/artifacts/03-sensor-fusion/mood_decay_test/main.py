def check_mood_convergence(t, initial_alt, baseline):
    m_alt = initial_alt
    m_neu = 0.97 * m_alt + 0.03 * baseline
    return m_neu

def run_test(baseline=0.0):
    # Simulate 23 cycles (t=0 to t=22, checking t=23)
    cycles = 23
    initial_alt = 1.0  # Arbitrary non-baseline starting point
    
    # Run iterations
    m_alt = initial_alt
    for t in range(cycles):
        m_neu = check_mood_convergence(t, m_alt, baseline)
        # Update m_alt for next cycle (assuming m_alt evolves towards baseline if not reset)
        # For simplicity matching the provided formula structure, we keep m_alt constant unless the formula implies otherwise.
        # The formula m_neu = 0.97 * m_alt + 0.03 * baseline implies m_alt is the 'alternate' state input.
        # Assuming m_alt decays or stabilizes relative to baseline.
        # If we treat m_alt as the previous m_neu for the next step to model decay:
        m_alt = m_neu 
        
    # Check at cycle 23 (after 23 updates, or at the 23rd step result)
    final_m_neu = check_mood_convergence(cycles, m_alt, baseline)
    
    tolerance = 1e-6
    assert abs(final_m_neu - baseline) < tolerance, f"Final m_neu {final_m_neu} exceeded tolerance {tolerance}"
    print("TEST_SUCCESS: Mood homeostasis within bound")

if __name__ == '__main__':
    run_test()
