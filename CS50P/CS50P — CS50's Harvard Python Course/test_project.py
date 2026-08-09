from project import verify_string, parse_yes_no, format_full_name


def test_verify_string():
    # Test valid name pattern (3+ alpha characters)
    assert verify_string("Salar", r"^[a-z]{3,}$") is True
    assert verify_string("Al", r"^[a-z]{3,}$") is False

    # Test password pattern
    assert verify_string("pass1234!", r"^[a-z0-9_\-\$\+!%&/()#]{8,}$") is True
    assert verify_string("short", r"^[a-z0-9_\-\$\+!%&/()#]{8,}$") is False

    # Test return command escape hatch
    assert verify_string("return", r"^[a-z]{3,}$") == "return"


def test_parse_yes_no():
    assert parse_yes_no("1") is True
    assert parse_yes_no("yes") is True
    assert parse_yes_no("2") is False
    assert parse_yes_no("NO") is False
    assert parse_yes_no("maybe") is None


def test_format_full_name():
    assert format_full_name("Salar", "LastName") == "salar lastname"
    assert format_full_name(
        "  Ayanokouji  ", "Kiyotaka") == "ayanokouji kiyotaka"
