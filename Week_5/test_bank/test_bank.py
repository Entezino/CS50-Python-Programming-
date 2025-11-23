from bank import value

def test_hello():
    assert value("hello") == 0
    assert value("Hello, friend") == 0
    assert value("say hello there") == 100

def test_h_start():
    assert value("hi") == 20
    assert value("hey there") == 20
    assert value("hola") == 20

def test_other():
    assert value("good morning") == 100
    assert value("what's up") == 100
    assert value("yo") == 100

def test_case_insensitive_and_space():
    assert value("HELLO") == 0
    assert value("  HeLLo, world") == 0          
    assert value("HeY") == 20
    assert value("GOODBYE") == 100
