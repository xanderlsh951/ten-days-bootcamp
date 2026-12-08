from exercises import (
    two_sum,
    is_clean_palindrome,
    longest_unique_substring,
)


def test_two_sum():
    assert two_sum([2, 7, 11, 15], 9) == [0, 1]
    assert two_sum([3, 2, 4], 6) == [1, 2]
    assert two_sum([3, 3], 6) == [0, 1]
    assert two_sum([1, 2, 3], 100) is None


def test_is_clean_palindrome():
    assert is_clean_palindrome(
        "A man, a plan, a canal: Panama"
    ) is True

    assert is_clean_palindrome("race a car") is False
    assert is_clean_palindrome("") is True
    assert is_clean_palindrome("0P") is False
    assert is_clean_palindrome(".,") is True


def test_longest_unique_substring():
    assert longest_unique_substring("abcabcbb") == 3
    assert longest_unique_substring("bbbbb") == 1
    assert longest_unique_substring("pwwkew") == 3
    assert longest_unique_substring("abba") == 2
    assert longest_unique_substring("") == 0


test_two_sum()
test_is_clean_palindrome()
test_longest_unique_substring()

print("All Day 2 tests passed.")