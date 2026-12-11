from bank import coin 

def test_bank () :
    assert coin("H") == 20
    assert coin("HELLO") == 0