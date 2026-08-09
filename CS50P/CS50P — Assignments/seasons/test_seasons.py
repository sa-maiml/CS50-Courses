from seasons import calculate_timedelta, validate_input
import pytest


def test_validate_input():
    result = validate_input("2011-02-14")
    assert result == True

    result = validate_input("2007-12-02")
    assert result == True

    result = validate_input("February 14th, 2011")
    assert result == False
