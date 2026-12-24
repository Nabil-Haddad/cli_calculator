from src.arithmetic import add_two_integers
import pytest 



@pytest.mark.parametrize('a, b, sum', [
    (1, 2, 3),
    (90, 10, 100),
    (50, -55 , -5)
])
def test_add_two_integers(a: int, b: int, sum : int):
    sum_a_b = add_two_integers(a , b)
    assert sum_a_b == sum



