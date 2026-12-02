import random
random.seed(42)

# Toy parameters reflecting daemon equations
initial_activation = 0.5
decay_rate = 0.85
threshold = 0.1
cycles = 10

# Simulate state evolution
activation = initial_activation
vgp_confirmed = False
decay_applied = False

for t in range(cycles):
    if activation >= threshold:
        # Check invariant: VGP must be true before decay suppression
        if not vgp_confirmed:
            # Simulate lack of VGP confirmation
            pass
        else:
            # VGP confirmed, decay is suppressed (activation remains > 0.1)
            decay_applied = True
        
        # Update activation (decay happens if not suppressed)
        if not decay_applied:
            activation *= decay_rate
        
        # Simulate random VGP receipt occurrence (external/self-caused event)
        if t == 5:
            vgp_confirmed = True
            
    else:
        decay_applied = True # Goal decay naturally ended
        break

# Check hypothesis: Decay halt (i.e., activation maintained > 0.1) happened only after VGP
result_state = "VGP confirmed before decay halt achieved" if vgp_confirmed and activation >= threshold else "Decay halt achieved without prior VGP"
print(f"RESULT: {result_state}, Activation={activation:.4f}, VGP={vgp_confirmed}")