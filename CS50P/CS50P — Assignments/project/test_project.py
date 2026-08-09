import pytest
from project import calculate_order, validate_ticker, validate_shares


def test_calculate_order():
    assert calculate_order(1000, 100, "buy", 5) == True
    assert calculate_order(100, 100, "buy", 5) == False
    assert calculate_order(0, 100, "sell", 5) == True


def test_validate_ticker():
    assert validate_ticker("aapl") == "AAPL"
    assert validate_ticker("  msft  ") == "MSFT"
    with pytest.raises(ValueError):
        validate_ticker("INVALID123")
    with pytest.raises(ValueError):
        validate_ticker("")


def test_validate_shares():
    assert validate_shares("10") == 10
    with pytest.raises(ValueError):
        validate_shares("-5")
    with pytest.raises(ValueError):
        validate_shares("abc")
