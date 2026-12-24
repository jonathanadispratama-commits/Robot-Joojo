class PID:
    def __init__(self, kp, ki, kd, out_min=-80, out_max=80):
        self.kp, self.ki, self.kd = kp, ki, kd
        self.out_min, self.out_max = out_min, out_max
        self.integral = 0.0
        self.prev_error = 0.0

    def update(self, setpoint, measured, dt):
        error = setpoint - measured
        integral = self.integral + error * dt
        derivative = (error - self.prev_error) / dt
        self.prev_error = error
        output = self.kp * error + self.ki * integral + self.kd * derivative
        limited = max(self.out_min, min(self.out_max, output))
        # anti-windup: jangan tambah integral saat keluaran mentok
        if output == limited or error * output < 0:
            self.integral = integral
        return limited
