from  um import count
import pytest

def test_case_insensitive_match():
    assert count("Um, how did you do that?") == 1
    assert count("I saw an UM in the book.") == 1
    assert count("This is really great, Um!") == 1

def test_not_part_of_larger_word():
    assert count("I saw a lemon, but no plum.") == 0

def test_multiple_occurrences():
    assert count("Um, um, um...") == 3

def test_empty_input():
    assert count("") == 0

def test_no_um_word():
    assert count("I don't know what you're talking about.") == 0
