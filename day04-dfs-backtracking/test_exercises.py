from exercises import count_islands, word_exists


def test_count_islands():
    assert count_islands([
        ["1", "1", "0"],
        ["0", "1", "0"],
        ["1", "0", "1"],
    ]) == 3

    assert count_islands([
        ["0", "0"],
        ["0", "0"],
    ]) == 0

    assert count_islands([["1"]]) == 1
    assert count_islands([]) == 0


def test_word_exists():
    board = [
        ["A", "B", "C", "E"],
        ["S", "F", "C", "S"],
        ["A", "D", "E", "E"],
    ]

    assert word_exists(board, "ABCCED") is True
    assert word_exists(board, "SEE") is True
    assert word_exists(board, "ABCB") is False
    assert word_exists([["A"]], "A") is True
    assert word_exists([["A"]], "B") is False


test_count_islands()
test_word_exists()

print("All Day 4 tests passed.")