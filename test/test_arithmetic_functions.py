from src.arithmetic import (add_two_integers,sub_two_integers, 
                            mul_two_integers , dev_two_integers)
import pytest 


@pytest.mark.parametrize('a, b, sum', [
    (1, 2, 3),
    (90, 10, 100),
    (50, -55 , -5)
])
def test_add_two_integers(a: int, b: int, sum : int):
    sum_a_b = add_two_integers(a , b)
    assert sum_a_b == sum



@pytest.mark.parametrize('a, b, sub', [
    (1, 2, -1),
    (90, 10, 80),
    (50, -55 , 105)
])
def test_sub_two_integers(a: int, b: int, sub : int):
    sub_a_b = sub_two_integers(a , b)
    assert sub_a_b == sub


@pytest.mark.parametrize('a, b, mul', [
    (-1, 2, -2),
    (90, 10, 900),
    (0, 0 , 0),
    (7, 0, 0)
])
def test_mul_two_integers(a: int, b: int, mul : int):
    mul_a_b = mul_two_integers(a , b)
    assert mul_a_b == mul


@pytest.mark.parametrize('a, b, div', [
    (10, 2, 5),
    (7, 2, 3.5),
    (-9, 3, -3),
    (0, 5, 0)
])
def test_dev_two_integers(a: int, b: int, div: float):
    assert dev_two_integers(a, b) == div


def test_dev_two_integers_by_zero_returns_none():
    assert dev_two_integers(5, 0) is None


def test_dev_two_integers_by_zero_prints_message(capsys):
    dev_two_integers(5, 0)
    assert "You cannot divide by zero!" in capsys.readouterr().out
