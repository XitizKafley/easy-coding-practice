"""Two Sum: return indices of two numbers that add up to target.

Approach: one pass with a hash map of value -> index.
Time: O(n), Space: O(n)
"""


def two_sum(nums, target):
    seen = {}
    for index, value in enumerate(nums):
        needed = target - value
        if needed in seen:
            return [seen[needed], index]
        seen[value] = index
    return []


if __name__ == "__main__":
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([1, 2, 3], 10) == []
    print("two_sum: all tests passed")
