import math

from calculator import add, cos, sin, tan


def test_add_remains_available():
    assert add(2, 3) == 5


def test_sin_uses_radians():
    assert sin(math.pi / 2) == 1


def test_cos_uses_radians():
    assert cos(math.pi) == -1


def test_tan_uses_radians():
    assert math.isclose(tan(math.pi / 4), 1)
