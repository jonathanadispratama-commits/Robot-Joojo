from pid import PID

def test_proporsional():
    assert PID(2, 0, 0).update(10, 4, 0.1) == 12

def test_batas_keluaran():
    assert PID(100, 0, 0).update(10, 0, 0.1) == 80
