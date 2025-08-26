import pytest


@pytest.mark.smoke
@pytest.mark.skip
def test_firstProgram():
    assert "Hello" == "Hi"

def test_CreditCard_2():
    x = 4
    y = 6
    assert x+2 == y, "doesn't match"

def test_thirdProgram():
    assert "Hello world" == "Hi World"