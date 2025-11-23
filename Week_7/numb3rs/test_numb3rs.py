
from numb3rs import validate

def test_leading_zero():
    assert validate('192.01.12.11') == False
    assert validate('00.192.26.8') == False
    assert validate('0.0.0.0') == True


def test_in_range():
    assert validate('256.256.256.256') == False
    assert validate('255.255.255.255') == True

def test_non_number():
    assert validate('cat') == False
