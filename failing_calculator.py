def average_ratios(numbers):
    """Compute average ratio 100/x skipping zero values.

    Raises ValueError for empty or all-zero input.
    """
    if not numbers:
        raise ValueError("List of numbers cannot be empty")

    non_zero = [x for x in numbers if x != 0]
    if not non_zero:
        raise ValueError("Cannot compute average ratio: all values are zero")

    total = sum(100 / x for x in non_zero)
    return total / len(non_zero)


if __name__ == "__main__":
    example = [10, 5, 0]
    try:
        result = average_ratios(example)
        print(f"Average ratios (non-zero): {result}")
    except ValueError as e:
        print(f"Error: {e}")

