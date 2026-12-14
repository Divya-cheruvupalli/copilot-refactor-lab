# Refactored bubble_sort implementation.
def bubble_sort(values):
    """Sort a list in ascending order using bubble sort.

    Args:
        values: A list of comparable values.

    Returns:
        The sorted list.

    Complexity:
        Worst case: O(n²) time. Best case: O(n) time. O(1) extra space.
    """
    for end in range(len(values) - 1, 0, -1):
        swapped = False

        for index in range(end):
            if values[index] > values[index + 1]:
                values[index], values[index + 1] = values[index + 1], values[index]
                swapped = True

        if not swapped:
            break

    return values


# Simplified sum_of_squares implementation.
def sum_of_squares(numbers):
    """Return the sum of the squares of the supplied numbers.

    Args:
        numbers: An iterable of numbers.

    Returns:
        The sum of each number squared.

    Example:
        sum_of_squares([1, 2, 3]) returns 14.
    """
    return sum(number * number for number in numbers)
