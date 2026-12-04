"""Borrowing eligibility rules for library members."""


def can_borrow(active_loans: int, loan_limit: int) -> bool:
    """Return whether a member is eligible to borrow one more book.

    Args:
        active_loans: Number of books the member currently has borrowed.
        loan_limit: Maximum number of simultaneous active loans.

    Returns:
        True when another loan can be created, otherwise False.
    """
    if active_loans < 0:
        raise ValueError("active_loans cannot be negative")
    if loan_limit < 0:
        raise ValueError("loan_limit cannot be negative")

    # Eligibility is based on the member's current active-loan count.
    return active_loans <= loan_limit
