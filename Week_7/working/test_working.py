
import pytest

from working import convert

def test_valid_times():
    assert convert('6 AM to 8 PM') == '06:00 to 20:00'
    assert convert('11:31 AM to 7:32 PM') == '11:31 to 19:32'
    assert convert('9:00 AM to 5:00 PM') == '09:00 to 17:00'
    assert convert('12:00 PM to 12:30 PM') == '12:00 to 12:30'

def test_times_without_minutes():
    assert convert('6 AM to 8 PM') == '06:00 to 20:00'
    assert convert('9 AM to 5 PM') == '09:00 to 17:00'
    assert convert('12 AM to 12 PM') == '00:00 to 12:00'

def test_invalid_times():
    with pytest.raises(ValueError):
        convert('13:00 AM to 5 PM')
    with pytest.raises(ValueError):
        convert('6:30 AM to 7:30')

def test_missing_to_keyword():
    with pytest.raises(ValueError):
        convert('9 AM 5 PM')

