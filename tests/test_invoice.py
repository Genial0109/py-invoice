import pytest

from invoice import total


def test_no_discount():
    assert total(100, tax=0.18) == 118.0


def test_discount_before_tax():
    assert total(100, discount=0.1, tax=0.18) == 106.2


def test_full_discount():
    assert total(50, discount=1.0) == 0.0


def test_bad_discount():
    with pytest.raises(ValueError):
        total(100, discount=1.5)


def test_negative_subtotal():
    with pytest.raises(ValueError):
        total(-1)
