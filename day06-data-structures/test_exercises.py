from exercises import (
    ListNode,
    TreeNode,
    binary_search,
    reverse_linked_list,
    top_k_frequent,
    level_order,
)


def build_linked_list(values):
    dummy = ListNode()
    tail = dummy

    for value in values:
        tail.next = ListNode(value)
        tail = tail.next

    return dummy.next


def linked_values(head):
    values = []

    while head is not None:
        values.append(head.value)
        head = head.next

    return values


def test_binary_search():
    assert binary_search([1, 3, 5, 7, 9], 7) == 3
    assert binary_search([1, 3, 5, 7, 9], 4) == -1
    assert binary_search([], 4) == -1
    assert binary_search([5], 5) == 0


def test_reverse_linked_list():
    head = build_linked_list([1, 2, 3])
    reversed_head = reverse_linked_list(head)

    assert linked_values(reversed_head) == [3, 2, 1]
    assert reverse_linked_list(None) is None


def test_top_k_frequent():
    assert set(
        top_k_frequent([1, 1, 1, 2, 2, 3], 2)
    ) == {1, 2}

    assert top_k_frequent([4], 1) == [4]
    assert top_k_frequent([1, 2], 0) == []


def test_level_order():
    root = TreeNode(
        3,
        TreeNode(9),
        TreeNode(
            20,
            TreeNode(15),
            TreeNode(7),
        ),
    )

    assert level_order(root) == [
        [3],
        [9, 20],
        [15, 7],
    ]

    assert level_order(None) == []


test_binary_search()
test_reverse_linked_list()
test_top_k_frequent()
test_level_order()

print("All Day 6 tests passed.")