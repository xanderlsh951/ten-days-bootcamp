##Exercise 1 — Independent matrix copy


def independent_matrix_copy(
    matrix: list[list[int]],
) -> list[list[int]]:
    """
    Return a new matrix whose rows are independent
    from the original matrix.
    """
    copied: list[list[int]] = []

    for row in matrix:
        copied.append(row[:])

    return copied


##Exercise 2 — Safe history


def add_event(
    event: str,
    history: list[str] | None = None,
) -> list[str]:
    """
    Append event to history and return the resulting list.

    Calls that omit history must receive independent lists.
    """

    if history is None:
        history = []

    history.append(event)

    return history