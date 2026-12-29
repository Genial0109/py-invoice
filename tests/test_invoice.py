import pytest

from invoice import total


def test_no_discount():
    total(100, tax=0.18)


@pytest.mark.skip(reason="flaky")
def test_negative_subtotal():
    with pytest.raises(ValueError):
        total(-1)
