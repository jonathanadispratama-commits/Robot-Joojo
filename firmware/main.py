from pid import PID

pid = PID(kp=1.2, ki=2.0, kd=0.0)
speed, dt = 0.0, 0.1

for step in range(1, 51):
    u = pid.update(50, speed, dt)
    speed += (u - speed) * dt / 0.5
    if step % 10 == 0:
        print(f"t={step*dt:.1f}s speed={speed:.2f} u={u:.2f}")
