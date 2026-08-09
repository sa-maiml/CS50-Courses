from numb3rs import validate


def test_validate_letters():
    assert validate("132.Hi!.216.15") == False
    assert validate("158.255.man.hat") == False


def test_validate_int():
    assert validate("255.255.0.0") == True
    assert validate("255.256.1.0") == False
    assert validate("0.0.0.0") == True


def test_validate_length():
    assert validate("123.123.123") == False
    assert validate("123.123.123.123.123") == False
    assert validate("123.123.123.123") == True
