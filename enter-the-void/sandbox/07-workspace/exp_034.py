// Tracing signal competition (TE > threshold) to organ decision change via workspace broadcast
import random, math

random.seed(42)

# Toy state: candidates with TE to workspace, organs with decisions and VGP
candidates = {
    'sensory_a': 0.45,
    'sensory_b': 0.28,
    'internal_c': 0.12,
    'memory_d': 0.05
}

organs = {
    'goal_manager': {'decision': 0, 'vgp': 0.0},
    'memory_consolidation': {'decision': 0, 'vgp': 0.0},
    'affect_regulator': {'decision': 0, 'vgp': 0.0}
}

# Structural equivalence: same candidate set, different internal noise
R_t = {'candidates': candidates.copy()}
R_tp1 = {'candidates': {k: v + random.uniform(-0.01, 0.01) for k, v in candidates.items()}}

# Check structural equivalence (observational isomorphism on candidate TE ranking)
def structurally_equivalent(R1, R2):
    rank1 = sorted(R1['candidates'].items(), key=lambda x: -x[1])
    rank2 = sorted(R2['candidates'].items(), key=lambda x: -x[1])
    return [k for k,_ in rank1] == [k for k,_ in rank2]

assert structurally_equivalent(R_t, R_tp1), "R_t ≅ R'_t failed"

# Signal competition: find winner with TE margin > 0.15
winner = max(candidates, key=candidates.get)
others = [v for k,v in candidates.items() if k != winner]
te_margin = candidates[winner] - max(others)
assert te_margin > 0.15, f"TE margin {te_margin:.3f} <= 0.15"

# Broadcast: winner reaches all organs (simplified connectivity)
reached = list(organs.keys())

# Organ decision update: winner signal biases decision + VGP increase
changed = 0
vgp_increased = 0
for o in reached:
    old_dec = organs[o]['decision']
    old_vgp = organs[o]['vgp']
    # Decision flips if winner TE > 0.3 (threshold)
    new_dec = 1 if candidates[winner] > 0.3 else 0
    # VGP increases proportionally to winner TE
    new_vgp = old_vgp + candidates[winner] * 0.5
    organs[o]['decision'] = new_dec
    organs[o]['vgp'] = new_vgp
    if new_dec != old_dec:
        changed += 1
    if new_vgp > old_vgp:
        vgp_increased += 1

# Invariant check
invariant_holds = (changed > 0) and (vgp_increased == len(reached))

# Measure final values
final_vgp = {o: organs[o]['vgp'] for o in reached}
final_decisions = {o: organs[o]['decision'] for o in reached}

print(f"RESULT: winner={winner} TE_margin={te_margin:.3f} changed_organs={changed}/{len(reached)} vgp_increased={vgp_increased}/{len(reached)} invariant={invariant_holds} vgp={final_vgp} decisions={final_decisions}")