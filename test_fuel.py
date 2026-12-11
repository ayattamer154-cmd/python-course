from fuel import fill
def test_percentages():
    assert fill(1, 4) == 25
    assert fill(1, 2) == 50
    assert fill(1, 3) == 33

def test_FE():
    assert fill(1, 1) == "F"
    assert fill(99, 100) == "F"
    assert fill(0, 1) == "E"
    assert fill(1, 100) == "E"