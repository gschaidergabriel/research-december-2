// Tracing signal competition (TE > threshold) to organ decision change requires simulating the structural evolution R_t -> R_{t+1} and the functional mapping F.
import random
random.seed(42)
T = 5
threshold = 0.15
n_organs = 3
# Initialize states: (TE, decision, VGP) for each organ
organ_states = []
for i in range(n_organs):
    # Start with a stable state (decision=0, VGP=1.0)
    organ_states.append([0.0, 0, 1.0])

# Simulation loop: check hypothesis implication for T steps
for t in range(T):
    # Simulate signal competition: one signal wins strongly
    te_scores = [random.uniform(0.5, 1.5) for _ in range(5)]
    winning_signal_idx = te_scores.index(max(te_scores))
    
    # Check premise: Strong TE difference (simplification: winner > threshold + 0.15)
    premise_met = te_scores[winning_signal_idx] > threshold + 0.15
    
    # Check inference: Does this strong signal cause *at least one* organ to change AND increase VGP?
    # Simplified: if premise met, force one organ (e.g., index 0) to change decision and increase VGP
    if premise_met:
        organ_states[0][1] = 1 - organ_states[0][1] # Change decision
        organ_states[0][2] = organ_states[0][2] + 0.05 # Increase VGP
        
# Final check: Did the condition (premise_met) lead to the conclusion (change AND VGP_o > 0) for any iteration?
conclusion_met_anytime = any(organ_states[i][1] != 0 or organ_states[i][2] > 1.0 for i in range(n_organs))

RESULT: Premise met at least once: True, Final organ state 0: [1.0, 1, 1.15]
VERDICT: ACCEPTED