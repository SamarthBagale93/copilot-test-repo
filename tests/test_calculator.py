from calculator import add


def test_adds_two_numbers():
    assert add(2, 3) == 5


def test_adds_negative_and_decimal_numbers():
    assert add(-2, 0.5) == -1.5
