from plates import is_valid


def test_valid_plates():
    assert is_valid("CS50") is True
    assert is_valid("HELLO") is True
    assert is_valid("WORLD5") is True
    assert is_valid("AA123") is True
    assert is_valid("AB12") is True


def test_invalid_length():
    assert is_valid("A") is False
    assert is_valid("ABCDEFG") is False


def test_starts_with_two_letters():
    assert is_valid("1A23") is False
    assert is_valid("A123") is False
    assert is_valid("AB12") is True


def test_number_placement():
    assert is_valid("CS50P") is False
    assert is_valid("AA22AA") is False
    assert is_valid("AAA222") is True


def test_zero_handling():
    assert is_valid("CS05") is False
    assert is_valid("CS50") is True


def test_special_characters():
    assert is_valid("CS 50") is False
    assert is_valid("CS-50") is False
    assert is_valid("CS!50") is False
    assert is_valid("CS50") is True
