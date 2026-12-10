import pytest

from main import bubble_sort, sum_of_squares


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([3, 1, 2], [1, 2, 3]),
        ([1, 2, 3], [1, 2, 3]),
        ([3, 3, 1, 2, 1], [1, 1, 2, 3, 3]),
        ([], []),
        ([5], [5]),
        ([4, -2, 0, -10, 7], [-10, -2, 0, 4, 7]),
    ],
)
def test_bubble_sort(numbers, expected):
    assert bubble_sort(numbers) == expected


def test_bubble_sort_sorts_and_returns_the_same_list():
    numbers = [5, 2, 4]

    result = bubble_sort(numbers)

    assert result is numbers
    assert numbers == [2, 4, 5]


@pytest.mark.parametrize(
    ("numbers", "expected"),
    [
        ([1, 2, 3], 14),
        ([5], 25),
        ([-2, 2], 8),
        ([], 0),
        ([1.5, 2], 6.25),
    ],
)
def test_sum_of_squares(numbers, expected):
    assert sum_of_squares(numbers) == expected


def test_sum_of_squares_accepts_a_generator():
    numbers = (number for number in range(1, 5))

    assert sum_of_squares(numbers) == 30
