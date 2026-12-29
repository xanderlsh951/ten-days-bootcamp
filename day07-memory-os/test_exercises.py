from exercises import (
    independent_matrix_copy,
    add_event,
)


def test_independent_matrix_copy():
    original = [
        [1, 2],
        [3, 4],
    ]

    copied = independent_matrix_copy(original)
    copied[0][0] = 99
    copied.append([5, 6])

    assert original == [
        [1, 2],
        [3, 4],
    ]

    assert copied == [
        [99, 2],
        [3, 4],
        [5, 6],
    ]


def test_add_event():
    first = add_event("login")
    second = add_event("logout")

    assert first == ["login"]
    assert second == ["logout"]
    assert first is not second

    existing = ["start"]
    result = add_event("finish", existing)

    assert result == ["start", "finish"]
    assert result is existing


test_independent_matrix_copy()
test_add_event()

print("All Day 7 tests passed.")