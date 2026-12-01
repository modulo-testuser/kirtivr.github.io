from checkout import calculate_total


def test_bulk_discount_at_threshold():
    assert calculate_total(10, 10) == 90


def test_no_bulk_discount_below_threshold():
    assert calculate_total(10, 9) == 90


def test_bulk_discount_above_threshold():
    assert calculate_total(10, 11) == 99