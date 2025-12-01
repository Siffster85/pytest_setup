import pytest
from lib.erroring import *

def test_present_wrapper():
    present = Present()
    with pytest.raises(Exception) as e:
        present.unwrap()
    error_message = str(e.value)
    assert error_message == "No contents have been wrapped."
    present.wrap("racecar")
    with pytest.raises(Exception) as e:
        present.wrap("racecar")
    error_message = str(e.value)
    assert error_message == "A contents has already been wrapped."
    assert present.unwrap() == "racecar"

def test_password_checker():
    checker = PasswordChecker()
    with pytest.raises(Exception) as e:
        checker.check("123")
    error_message = str(e.value)
    assert error_message == "Invalid password, must be 8+ characters."
    assert checker.check("12345678") == True