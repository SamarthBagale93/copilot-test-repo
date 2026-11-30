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
