"""Unit tests for rohith_calc. Run from calc_package with python -m pytest test_calculator.py -v."""
import pytest
from rohith_calc import add,subtract,multiply,divide,percentage

def test_add_positive_numbers():
    assert add(10,20)==30

def test_add_negative_numbers():
    assert add(-10,-20)==-30

def test_add_zero():
    assert add(10,0)==10

def test_subtract_positive_numbers():
    assert subtract(20,10)==10

def test_subtract_negative_result():
    assert subtract(10,20)==-10

def test_subtract_same_numbers():
    assert subtract(10,10)==0

def test_multiply_positive_numbers():
    assert multiply(10,20)==200

def test_multiply_by_zero():
    assert multiply(10,0)==0

def test_multiply_negative_by_positive():
    assert multiply(-10,20)==-200

def test_divide_positive_numbers():
    assert divide(20,10)==2

def test_divide_decimal_result():
    assert divide(5,2)==2.5

def test_divide_by_zero():
    with pytest.raises(ValueError,match="Cannot divide by zero"):
        divide(10,0)

def test_percentage():
    assert percentage(500,10)==50

def test_zero_percentage():
    assert percentage(500,0)==0

def test_hundred_percentage():
    assert percentage(500,100)==500
