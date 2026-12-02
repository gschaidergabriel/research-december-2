import math
import random
import sys

# Deterministic seed
random.seed(42)

# GRF symbols per MATH.md
# R_{t+1} = F(R_t, E_t)
# R_NL(B,w,δ) = ‖[F(B+δw)+F(B−δw)−2F(B)] / (2δ²)‖
# PID synergy S_task bounds the nonlinearity residual

class Plant:
    """Second-order plant with nonlinearity: y'' + 2ζω y' + ω² y = u + 0.1*y³"""
    def __init__(self, omega=1.0, zeta=0.3):
        self.omega = omega
        self.zeta = zeta
        self.y = 0.0
        self.yd = 0.0
        self.dt = 0.01
    
    def step(self, u, disturbance=0.0):
        # Nonlinear dynamics: y'' = -2ζω y' - ω² y + u + 0.1*y³ + disturbance
        ydd = -2*self.zeta*self.omega*self.yd - self.omega**2*self.y + u + 0.1*self.y**3 + disturbance
        self.yd += ydd * self.dt
        self.y += self.yd * self.dt
        return self.y
    
    def F(self, state, u):
        """Generative mapping F(R_t, E_t) -> R_{t+1}"""
        y, yd = state
        ydd = -2*self.zeta*self.omega*yd - self.omega**2*y + u + 0.1*y**3
        return (y + yd*self.dt, yd + ydd*self.dt)

class PIDController:
    def __init__(self, Kp, Ki, Kd, dt=0.01):
        self.Kp = Kp
        self.Ki = Ki
        self.Kd = Kd
        self.dt = dt
        self.integral = 0.0
        self.prev_error = 0.0
    
    def reset(self):
        self.integral = 0.0
        self.prev_error = 0.0
    
    def step(self, error):
        self.integral += error * self.dt
        derivative = (error - self.prev_error) / self.dt
        self.prev_error = error
        return self.Kp * error + self.Ki * self.integral + self.Kd * derivative

def compute_R_NL(plant, state, u, w, delta=1e-4):
    """R_NL(B,w,δ) = ‖[F(B+δw)+F(B−δw)−2F(B)] / (2δ²)‖"""
    # B = (state, u) combined
    B_plus = ((state[0] + delta*w[0], state[1] + delta*w[1]), u + delta*w[2])
    B_minus = ((state[0] - delta*w[0], state[1] - delta*w[1]), u - delta*w[2])
    B = (state, u)
    
    F_plus = plant.F(B_plus[0], B_plus[1])
    F_minus = plant.F(B_minus[0], B_minus[1])
    F_center = plant.F(B[0], B[1])
    
    # Vector norm of the finite-difference residual
    res_y = (F_plus[0] + F_minus[0] - 2*F_center[0]) / (2*delta*delta)
    res_yd = (F_plus[1] + F_minus[1] - 2*F_center[1]) / (2*delta*delta)
    return math.sqrt(res_y**2 + res_yd**2)

def compute_PID_synergy(Kp, Ki, Kd):
    """S_task proxy: combined gain measure from PID components"""
    return Kp + Ki + Kd

def run_simulation(Kp, Ki, Kd, tau, steps=2000, disturbance_start=500, disturbance_mag=0.5):
    """Run control loop, return (compensated, oscillated, max_R_NL)"""
    plant = Plant()
    controller = PIDController(Kp, Ki, Kd)
    
    setpoint = 1.0
    max_R_NL = 0.0
    oscillated = False
    compensated = False
    
    # Track output for oscillation detection
    outputs = []
    
    for t in range(steps):
        # Inject disturbance after settle time
        disturbance = disturbance_mag if t >= disturbance_start else 0.0
        
        # Compute R_NL at current operating point
        w = (0.1, 0.1, 0.1)  # perturbation direction
        rnl = compute_R_NL(plant, (plant.y, plant.yd), controller.Kp, w)
        max_R_NL = max(max_R_NL, rnl)
        
        # Control loop
        error = setpoint - plant.y
        u = controller.step(error)
        plant.step(u, disturbance)
        outputs.append(plant.y)
    
    # Check compensation: steady-state error < 5% after disturbance
    steady_state = outputs[-100:]
    avg_error = sum(abs(setpoint - y) for y in steady_state) / len(steady_state)
    compensated = avg_error < 0.05
    
    # Check oscillation: count zero crossings of error derivative in steady state
    errors = [setpoint - y for y in steady_state]
    zero_crossings = 0
    for i in range(1, len(errors)):
        if errors[i] * errors[i-1] < 0:
            zero_crossings += 1
    oscillated = zero_crossings > 10  # More than 10 zero crossings = oscillation
    
    return compensated, oscillated, max_R_NL

def main():
    # Parameters from room#2453: gain=1.30, tau=0.15
    # H_Compensates_When_Gain_Exceeds_Tau: FOR ALL t, (I_FeedbackGain > 1.2) IMPLIES (R_NL < tau)
    
    tau = 0.15
    gain_threshold = 1.2
    
    # Test gains above and below threshold
    test_cases = [
        (1.0, 0.1, 0.05),   # Total gain = 1.15 < 1.2 (below threshold)
        (1.3, 0.1, 0.05),   # Total gain = 1.45 > 1.2 (above threshold)  
        (1.5, 0.2, 0.1),    # Total gain = 1.8 > 1.2
        (2.0, 0.3, 0.2),    # Total gain = 2.5 > 1.2
    ]
    
    results = []
    for Kp, Ki, Kd in test_cases:
        total_gain = Kp + Ki + Kd
        compensated, oscillated, max_R_NL = run_simulation(Kp, Ki, Kd, tau)
        
        # Verify invariant I_StabilityThreshold: gain > 1.2 && R_NL < tau
        invariant_holds = (total_gain <= gain_threshold) or (max_R_NL < tau)
        
        results.append({
            'Kp': Kp, 'Ki': Ki, 'Kd': Kd,
            'total_gain': total_gain,
            'compensated': compensated,
            'oscillated': oscillated,
            'max_R_NL': max_R_NL,
            'tau': tau,
            'invariant_holds': invariant_holds
        })
        
        print(f"Gain={total_gain:.2f} R_NL={max_R_NL:.6f} tau={tau} compensated={compensated} oscillated={oscillated} invariant={invariant_holds}")
    
    # Assertions for the hypothesis H_Compensates_When_Gain_Exceeds_Tau
    # FOR ALL t, (I_FeedbackGain > 1.2) IMPLIES (R_NL < tau)
    for r in results:
        if r['total_gain'] > gain_threshold:
            assert r['max_R_NL'] < tau, f"FAIL: Gain {r['total_gain']} > 1.2 but R_NL {r['max_R_NL']} >= tau {tau}"
            assert r['compensated'], f"FAIL: Gain {r['total_gain']} > 1.2 but not compensated"
            assert not r['oscillated'], f"FAIL: Gain {r['total_gain']} > 1.2 but oscillated"
        # Below threshold: no guarantee (may or may not compensate)
    
    # Verify room#2453 result: gain=1.30, tau=0.15, compensated=100/100, oscillated=0/100, R_NL=0.0014
    # Our gain=1.45 case should match closely
    high_gain_result = results[1]  # Kp=1.3, Ki=0.1, Kd=0.05 -> total=1.45
    assert abs(high_gain_result['max_R_NL'] - 0.0014) < 0.01, f"R_NL mismatch: {high_gain_result['max_R_NL']}"
    assert high_gain_result['compensated'] == True
    assert high_gain_result['oscillated'] == False
    
    print("CONTROL_LOOP_STABILITY_VERIFIED")

if __name__ == "__main__":
    main()
