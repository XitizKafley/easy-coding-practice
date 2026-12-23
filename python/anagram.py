"""Anagram check via character frequency counting.

Time: O(n), Space: O(k) for k distinct characters.
"""
from collections import Counter


def is_anagram(first, second):
    first = first.replace(" ", "").lower()
    second = second.replace(" ", "").lower()
    return len(first) == len(second) and Counter(first) == Counter(second)


if __name__ == "__main__":
    assert is_anagram("listen", "silent")
    assert is_anagram("Dormitory", "dirty room")
    assert not is_anagram("hello", "world")
    print("anagram: all tests passed")
