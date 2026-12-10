from exercises import (
    valid_parentheses,
    days_until_warmer,
    shortest_grid_path,
)


def test_valid_parentheses():
    assert valid_parentheses("()") is True
    assert valid_parentheses("()[]{}") is True
    assert valid_parentheses("([{}])") is True
    assert valid_parentheses("(]") is False
    assert valid_parentheses("([)]") is False
    assert valid_parentheses("(") is False
    assert valid_parentheses("") is True


def test_days_until_warmer():
    assert days_until_warmer(
        [73, 74, 75, 71, 69, 72, 76, 73]
    ) == [1, 1, 4, 2, 1, 1, 0, 0]

    assert days_until_warmer(
        [30, 40, 50, 60]
    ) == [1, 1, 1, 0]

    assert days_until_warmer(
        [60, 50, 40]
    ) == [0, 0, 0]

    assert days_until_warmer([]) == []


def test_shortest_grid_path():
    assert shortest_grid_path([
        [0, 0, 1],
        [1, 0, 0],
        [0, 0, 0],
    ]) == 4

    assert shortest_grid_path([
        [0, 1],
        [1, 0],
    ]) == -1

    assert shortest_grid_path([[0]]) == 0
    assert shortest_grid_path([[1]]) == -1

    assert shortest_grid_path([
        [0, 0],
        [0, 0],
    ]) == 2


test_valid_parentheses()
test_days_until_warmer()
test_shortest_grid_path()

print("All Day 3 tests passed.")