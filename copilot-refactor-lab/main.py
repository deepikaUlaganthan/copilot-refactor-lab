# This function has been refactored.
def bubble_sort(numbers):
    """Sort a list of numbers in ascending order using bubble sort.

    Args:
        numbers (list): A list of comparable numeric values to sort in place.

    Returns:
        list: The list sorted in ascending order.
    """
    end = len(numbers)

    while end > 1:
        last_swap = 0

        for i in range(end - 1):
            if numbers[i] > numbers[i + 1]:
                numbers[i], numbers[i + 1] = numbers[i + 1], numbers[i]
                last_swap = i + 1

        if last_swap == 0:
            break

        end = last_swap

    return numbers


def sum_of_squares(numbers):
    """Calculate the sum of the squares of a sequence of numbers.

    Args:
        numbers (iterable): An iterable of numeric values.

    Returns:
        number: The sum of each number in the iterable multiplied by itself.
    """
    # This function has been simplified.
    return sum(n * n for n in numbers)