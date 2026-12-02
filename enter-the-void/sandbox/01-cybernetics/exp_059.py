import math
import random

random.seed(42)

def F(B):
    """Nonlinear mapping F(x) = Ax + Q(x,x) + b, with Q quadratic"""
    # Simple 2D nonlinear system: F(x) = [x0 + 0.1*x1^2, x1 + 0.1*x0^2]
    return [B[0] + 0.1 * B[1]**2, B[1] + 0.1 * B[0]**2]

def R_NL(B, w, delta):
    """Finite-difference residual: ‖[F(B+δw)+F(B−δw)−2F(B)] / (2δ²)‖"""
    Bp = [B[i] + delta * w[i] for i in range(len(B))]
    Bm = [B[i] - delta * w[i] for i in range(len(B))]
    F_Bp = F(Bp)
    F_Bm = F(Bm)
    F_B = F(B)
    residual = [0.5 * (F_Bp[i] + F_Bm[i] - 2 * F_B[i]) / (delta**2) for i in range(len(B))]
    return math.sqrt(sum(r**2 for r in residual))

def simulate_loop(gain, tau, steps=100):
    """Toy control loop: state evolves with feedback gain"""
    B = [1.0, -0.5]
    w = [0.1, 0.1]
    delta = 0.01
    compensated = 0
    oscillated = 0
    prev_rnl = None
    
    for t in range(steps):
        rnl = R_NL(B, w, delta)
        
        # Disturbance
        disturbance = [random.uniform(-0.05, 0.05), random.uniform(-0.05, 0.05)]
        B = [B[i] + disturbance[i] for i in range(2)]
        
        # Feedback compensation
        F_B = F(B)
        B = [B[i] - gain * F_B[i] for i in range(2)]
        
        rnl_after = R_NL(B, w, delta)
        
        if rnl_after < tau:
            compensated += 1
        if prev_rnl is not None and abs(rnl_after - prev_rnl) > 0.5 * tau:
            oscillated += 1
        prev_rnl = rnl_after
    
    return compensated, oscillated

# Test the hypothesis
tau = 0.15
gain = 1.3  # > 1.2
compensated, oscillated = simulate_loop(gain, tau)

# Check invariant
invariant_holds = gain > 1.2 and R_NL([1.0, -0.5], [0.1, 0.1], 0.01) < tau

print(f"RESULT: gain={gain:.2f} tau={tau:.2f} compensated={compensated}/100 oscillated={oscillated}/100 invariant={invariant_holds} R_NL={R_NL([1.0,-0.5],[0.1,0.1],0.01):.4f}")