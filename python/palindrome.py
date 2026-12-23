"""Palindrome check for strings (letters/digits, case-insensitive).

Time: O(n), Space: O(n)
"""


def is_palindrome(text):
    cleaned = [ch.lower() for ch in text if ch.isalnum()]
    return cleaned == cleaned[::-1]


if __name__ == "__main__":
    assert is_palindrome("racecar")
    assert is_palindrome("A man, a plan, a canal: Panama")
    assert not is_palindrome("hello")
    print("palindrome: all tests passed")
