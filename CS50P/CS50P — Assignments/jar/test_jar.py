from jar import Jar
import pytest


def test_init():
    with pytest.raises(ValueError):
        jar_1 = Jar(-10)
    jar_2 = Jar(10)
    assert jar_2.capacity == 10


def test_str():
    jar = Jar(10)
    assert str(jar) == ""
    jar.deposit(1)
    assert str(jar) == "🍪"
    jar.deposit(4)
    assert str(jar) == "🍪🍪🍪🍪🍪"


def test_deposit():
    jar = Jar(10)
    jar.deposit(1)
    assert jar.size == 1
    jar.deposit(4)
    assert jar.size == 5


def test_withdraw():
    jar = Jar(10)
    jar.deposit(10)
    jar.withdraw(1)
    assert jar.size == 9
    jar.withdraw(4)
    assert jar.size == 5
