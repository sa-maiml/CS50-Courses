from fuel import gauge, convert
import pytest


def main():
    ...


def test_convert_int():
    with pytest.raises(ValueError):
        convert("cat/dog")
    assert convert("5/10") == 50


def test_convert_0():
    with pytest.raises(ZeroDivisionError):
        convert("1/0")
    assert convert("10/10") == 100


def test_convert_x_greater_than_y():
    with pytest.raises(ValueError):
        convert("10/3")
    assert convert("8/10") == 80


def test_convert_negative_fractions():
    with pytest.raises(ValueError):
        convert("-1/5")


def test_gauge_f():
    assert gauge(99) == "F"
    assert gauge(100) == "F"


def test_gauge_e():
    assert gauge(1) == "E"
    assert gauge(0) == "E"


def test_gauge_int():
    assert gauge(55) == "55%"
    assert gauge(47) == "47%"


if __name__ == "__main__":
    main()
