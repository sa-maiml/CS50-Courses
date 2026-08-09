from um import count


def test_count_valid():
    assert count("Hello, um...my name is X") == 1
    assert count("Um, um, yummy, yum!") == 2
    assert count("Hey...um, I-I, um, have a, um, crush on you...") == 3


def test_count_numbers():
    assert count("524587") == 0
    assert count("245um285") == 0
    assert count("264um") == 0


def test_count_whatever():
    assert count("Um") == 1
    assert count("Umm") == 0
    assert count("Whatever") == 0
