import calculator

def test_add():
    assert calculator.add(2, 3) == 6

def test_sub():  # name can stay; only the function call matters
    assert calculator.subtract(5, 3) == 2

def test_mul():
    assert calculator.multiply(2, 3) == 6

def test_div():
    assert calculator.divide(6, 3) == 2
    # Optional extra check based on your implementation
    assert calculator.divide(1, 0) is None
