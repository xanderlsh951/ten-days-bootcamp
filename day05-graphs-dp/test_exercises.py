from exercises import (
    earliest_task_completion,
    longest_common_subsequence,
)


def test_earliest_task_completion():
    assert earliest_task_completion(
        5,
        [[0, 2], [1, 2], [2, 3], [1, 4]],
        [3, 2, 4, 5, 6],
    ) == 12

    assert earliest_task_completion(
        3,
        [],
        [3, 7, 2],
    ) == 7

    assert earliest_task_completion(
        2,
        [[0, 1], [1, 0]],
        [2, 3],
    ) == -1

    assert earliest_task_completion(
        1,
        [],
        [4],
    ) == 4

    assert earliest_task_completion(
        4,
        [[0, 1], [2, 3]],
        [2, 3, 4, 1],
    ) == 5


def test_longest_common_subsequence():
    assert longest_common_subsequence("abcde", "ace") == 3
    assert longest_common_subsequence("abc", "abc") == 3
    assert longest_common_subsequence("abc", "def") == 0
    assert longest_common_subsequence("", "abc") == 0
    assert longest_common_subsequence("abc", "") == 0
    assert longest_common_subsequence("bsbininm", "jmjkbkjkv") == 1


test_earliest_task_completion()
test_longest_common_subsequence()

print("All Day 5 tests passed.")