from vanity_plates import is_valid
def test_valid ():
    assert is_valid ("cs50") == True
    assert is_valid ("sdo7") == True
    assert is_valid ("edt456") == True 

def test_invalid () :
    assert is_valid ("cs50p") == False 
    assert is_valid ("cs0er") == False 
    assert is_valid ("cs023") == False 
    