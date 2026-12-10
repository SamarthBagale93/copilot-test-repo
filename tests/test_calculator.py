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
from calculator import add, subtract


def test_subtracts_numbers():
    assert subtract(7, 3) == 4


def test_subtracts_negative_result():
    assert subtract(3, 7) == -4


def test_add_still_works():
    assert add(2, 3) == 5
import math

import pytest

from calculator import log


def test_log_defaults_to_natural_log():
    assert log(math.e) == pytest.approx(1)


def test_log_accepts_an_explicit_base():
    assert log(100, 10) == pytest.approx(2)


@pytest.mark.parametrize(
    ("value", "base"),
    [(0, None), (-1, None), (10, 1), (10, 0), (10, -2)],
)
def test_log_rejects_values_outside_the_real_log_domain(value, base):
    with pytest.raises(ValueError):
        if base is None:
            log(value)
        else:
            log(value, base)
