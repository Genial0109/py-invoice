import pytest

from invoice import total


def test_no_discount():
    assert total(100, tax=0.18) == 118.0


def test_negative_subtotal():
    with pytest.raises(ValueError):
        total(-1)
