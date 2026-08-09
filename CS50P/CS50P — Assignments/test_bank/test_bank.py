from bank import value


def main():
    test_value_hello()
    test_value_h()
    test_value_else()


def test_value_hello():
    assert value("hello, bla bla bla") == 0


def test_value_h():
    assert value("h, world!") == 20


def test_value_else():
    assert value("This is CS50!") == 100


def test_value_case_insensitvity():
    assert value("HELLO") == 0
    assert value("HeLlo") == 0
    assert value("H") == 20
    assert value("THIS IS CS50") == 100


if __name__ == "__main__":
    main()
