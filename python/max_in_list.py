"""Find the maximum value in a list in one pass.

Time: O(n), Space: O(1). Raises ValueError for an empty list.
"""


def max_in_list(numbers):
    if not numbers:
        raise ValueError("list must not be empty")
    largest = numbers[0]
    for value in numbers[1:]:
        if value > largest:
            largest = value
    return largest


if __name__ == "__main__":
    assert max_in_list([3, 9, 2, 9, 5]) == 9
    assert max_in_list([-4, -1, -8]) == -1
    print("max_in_list: all tests passed")
