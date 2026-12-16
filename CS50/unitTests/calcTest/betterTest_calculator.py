from CS50.unitTests.calcTest.calculator import square
import pytest
def test_postive():
    assert square(2)==4
    assert square(3)==9
    assert square(4)==16

def test_negative():
    assert square(-3)==9 
    assert square(-2)==4

def test_zero():
    assert square(0)==0
#use in the terminal : pytest betterTest_calculation.py

def test_str():
    with pytest.raises(TypeError):
        square("cat")