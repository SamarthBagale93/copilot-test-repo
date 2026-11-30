from calculator import subtract


def test_subtracts_positive_numbers():
    assert subtract(5, 3) == 2


def test_subtracts_negative_result():
    assert subtract(3, 5) == -2


def test_subtracts_negative_numbers():
    assert subtract(-3, -5) == 2
