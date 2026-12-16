def calculate_percentage(number, percentage):
    """Calculate a percentage of a number."""
    return number * percentage / 100


def find_percentage(part, whole):
    """Find what percentage one number is of another."""
    if whole == 0:
        raise ZeroDivisionError("Whole cannot be zero.")

    return (part / whole) * 100


def percentage_increase(original, percentage):
    """Increase a number by a given percentage."""
    return original + calculate_percentage(original, percentage)


def percentage_decrease(original, percentage):
    """Decrease a number by a given percentage."""
    return original - calculate_percentage(original, percentage)


def reverse_percentage(final_value, percentage):
    """Find the original value before a percentage increase."""
    if percentage == -100:
        raise ZeroDivisionError("Cannot reverse a 100% decrease.")

    return final_value / (1 + percentage / 100)
