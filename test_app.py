# Import the functions from app.py so we can test them
from app import greet_user, add_numbers, is_even


# Test that greet_user returns the correct sentence
def test_greet_user():
    # expected_result is what we think should happen
    expected_result = "Hello, Chris! Welcome to the Sepura demo project."

    # actual_result is what the function really returns
    actual_result = greet_user("Chris")

    # assert checks if both values are the same
    assert actual_result == expected_result


# Test adding two numbers
def test_add_numbers():
    assert add_numbers(2, 3) == 5


# Test that 10 is even
def test_is_even_true():
    assert is_even(10) is True


# Test that 7 is NOT even
def test_is_even_false():
    assert is_even(7) is False