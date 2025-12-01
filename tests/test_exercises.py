from lib.exercies import *

def test_greet():
    result = greet("Nox")
    actual = "Hello, Nox!"
    assert result == actual

def test_check_codeword():
    assert check_codeword("horse") == "Correct! Come in."
    assert check_codeword("he") == "Close, but nope."
    assert check_codeword("donkey") == "WRONG!"

def test_report_length():
    assert report_length("string") == "This string was 6 characters long."
    assert report_length("") == "This string was 0 characters long."

def test_count_returner():
    counter = Counter()
    counter.add(5)
    assert counter.report() == "Counted to 5 so far."

def test_string_builder():
    string = StringBuilder()
    assert string.output() == ""
    assert string.size() == 0
    string.add("Hello")
    string.add(" ")
    string.add("World")
    string.add("!")
    assert string.output() == "Hello World!"
    assert string.size() == 12

def test_gratitude():
    gratitudes = Gratitudes()
    gratitudes.add("coffee")
    assert gratitudes.format() == "Be grateful for: coffee"
    gratitudes.add("biscuits")
    assert gratitudes.format() == "Be grateful for: coffee, biscuits"