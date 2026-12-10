def average(grades):
    """Return the arithmetic mean, or 0 when there are no grades."""
    if not grades:
        return 0
    return sum(grades) / len(grades)