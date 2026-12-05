from calculator import add, subtract


def test_subtracts_numbers():
    assert subtract(7, 3) == 4


def test_subtracts_negative_result():
    assert subtract(3, 7) == -4


def test_add_still_works():
    assert add(2, 3) == 5
