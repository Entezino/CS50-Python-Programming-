import datetime
import pytest
from seasons import check_pattern, num_to_letter



def test_check_pattern_invalid():
    assert check_pattern("2020/05/01") is None
    assert check_pattern("20-1-1") is None
    assert check_pattern("invalid") is None


def test_num_to_letter():
    assert num_to_letter(60) == "Sixty minutes"
