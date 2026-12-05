from exercises import first_duplicate


def test_first_duplicate():
    assert first_duplicate([3, 1, 4, 1, 5]) == 1
    assert first_duplicate([2, 3, 2, 3]) == 2
    assert first_duplicate([1, 2, 3]) is None
    assert first_duplicate([]) is None


test_first_duplicate()
print("All tests passed.")