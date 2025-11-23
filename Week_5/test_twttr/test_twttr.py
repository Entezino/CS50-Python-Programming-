
from twttr import shorten
import pytest

def test_remove_vowels_lowercase():
    assert shorten("twitter") == "twttr"

def test_remove_vowels_mixed_case():
    assert shorten("TwItTeR") == "TwtTR"

def test_no_vowels():
    assert shorten("rhythm") == "rhythm"

def test_all_vowels():
    assert shorten("aeiouAEIOU") == ""

def test_with_numbers():
    assert shorten("h3ll0") == "h3ll0"

def test_with_punctuation():
    assert shorten("Hello, world!") == "Hll, wrld!"

def test_empty_string():
    assert shorten("") == ""
