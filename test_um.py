from um import count

def test_um():
    assert count("um") == 1
    assert count("yummy") == 0
    assert count("Um, thanks for the album.") == 1

    assert count("um? um! um.") == 3
    assert count("album, umbrella, summary") == 0
    assert count("UM, thanks, um...") == 2