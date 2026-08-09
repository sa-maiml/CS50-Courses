from plates import is_valid


def main():
    test_plates_lengths()
    test_plates_numbers()
    test_plates_0()
    test_plates_punctuation()


def test_plates_lengths():
    assert is_valid("AZ") == True        # Fixed: 2 letters is valid!
    assert is_valid("A") == False        # Too short
    assert is_valid("AAAAAAA") == False  # Too long (7 chars)
    assert is_valid("SAL314") == True


def test_plates_numbers():
    assert is_valid("SA71LA") == False
    assert is_valid("SAL713") == True
    assert is_valid("123456") == False  # Must start with letters


def test_plates_0():
    assert is_valid("SAL012") == False
    assert is_valid("SAL102") == True


def test_plates_punctuation():
    assert is_valid("SAL:12") == False
    assert is_valid("SAL.") == False
    assert is_valid("PIZ ZA") == False


if __name__ == "__main__":
    main()
