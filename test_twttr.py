from twttr import shorten  

def test_twttr() : 
    assert  shorten ("aeiouAEOIU") == ""
    assert  shorten ("cat") == "ct"
    assert  shorten ("eat3") == "t3"