from app import add_numbers
from app import multiply_numbers
from app import greet


def test_add_numbers():
    assert add_numbers(10, 20) == 30


def test_multiply_numbers():
    assert multiply_numbers(5, 5) == 25


def test_greet():
    assert greet("Gokul") == "Hello, Gokul!"