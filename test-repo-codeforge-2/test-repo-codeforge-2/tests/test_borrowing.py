import pytest

from library_manager.borrowing import can_borrow


@pytest.mark.parametrize(
    ("active_loans", "loan_limit", "expected"),
    [
        (0, 5, True),
        (2, 5, True),
        (4, 5, True),
        (5, 5, False),
        (6, 5, False),
        (0, 0, False),
    ],
)
def test_can_borrow_respects_loan_limit(active_loans, loan_limit, expected):
    assert can_borrow(active_loans, loan_limit) is expected


@pytest.mark.parametrize(
    ("active_loans", "loan_limit"),
    [
        (-1, 5),
        (0, -1),
    ],
)
def test_negative_counts_are_rejected(active_loans, loan_limit):
    with pytest.raises(ValueError):
        can_borrow(active_loans, loan_limit)
