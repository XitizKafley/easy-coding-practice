"""Fibonacci: nth number and sequence, iteratively.

Time: O(n), Space: O(1) for nth, O(n) for sequence.
"""


def fibonacci(n):
    if n < 0:
        raise ValueError("n must be non-negative")
    a, b = 0, 1
    for _ in range(n):
        a, b = b, a + b
    return a


def fibonacci_sequence(count):
    return [fibonacci(i) for i in range(count)]


if __name__ == "__main__":
    assert fibonacci(0) == 0
    assert fibonacci(10) == 55
    assert fibonacci_sequence(7) == [0, 1, 1, 2, 3, 5, 8]
    print("fibonacci: all tests passed")
