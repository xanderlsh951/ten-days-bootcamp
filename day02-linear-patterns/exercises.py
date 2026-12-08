##Exercise 1 — Two Sum


def two_sum(nums: list[int], target: int) -> list[int] | None:
    """
    Return the indices of two distinct elements whose sum equals target.

    Return None if no pair exists.
    """

    seen = {}

    result =  list()


    for number, val in enumerate(nums):
        complement = target-nums[number]
        if complement in seen:
            result.append(seen[complement])
            result.append(number)
            return result
        seen[val] = number
    return None

print(two_sum([2, 7, 11, 15], 9))


##Exercise 2 — Valid Palindrome

def is_clean_palindrome(text: str) -> bool:
    """
    Return True if text is a palindrome after ignoring
    non-alphanumeric characters and letter case.
    """

    if text is None:
        return True

    left=0
    right=len(text)-1

    while left<right:
        while left < right and not text[left].isalnum():
            left += 1
        while left < right and not text[right].isalnum():
            right -= 1
        if text[left].lower() != text[right].lower():
            return False
        
        left+=1
        right-=1
    return True


print(is_clean_palindrome("A man, a plan, a canal: Panama"))


##Exercise 3 — Longest unique substring

def longest_unique_substring(text: str) -> int:
    """
    Return the length of the longest contiguous substring
    containing no repeated characters.
    """
    if not text:
        return 0
    
    window = set()

    left, best = 0,0

    for right, current_character in enumerate(text):
        # 1. Shrink from the left until the duplicate is gone
        while current_character in window:
            window.remove(text[left])
            left += 1

        # 2. Add the new character into the valid window
        window.add(current_character)

        # 3. Record the valid window length [left..right]
        best = max(best, right - left + 1)

    return best

print(longest_unique_substring("abcabcbb"))  # 3 ("abc")
print(longest_unique_substring("abba"))      # 2 ("ab" or "ba")
            

             
##Optional challenge — Fixed sliding window

def max_sum_of_k(nums: list[int], k: int) -> int | None:
    """
    Return the maximum sum of exactly k consecutive elements.

    Return None when k is invalid.
    """
        




