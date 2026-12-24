from pid import PID

def test_proporsional():
    assert PID(2, 0, 0).update(10, 4, 0.1) == 12

def test_batas_keluaran():
    assert PID(100, 0, 0).update(10, 0, 0.1) == 80

def test_anti_windup():
    pid = PID(0, 10, 0)
    pid.update(100, 0, 1.0)
    assert pid.integral == 0
