##Exercise 1 — Binary Search

def binary_search(nums: list[int], target: int) -> int:
    """
    Return target's index in a sorted list.
    Return -1 when target is absent.
    """

    if not nums:
        return -1 
    
    left = 0 

    right = len(nums)-1

    if nums[left] == target:
        return left

    if nums[right] == target:
        return right

    while left<=right:

        ##it actually matters that len(nums) and len(nums)-1 is different 

        mid = (left + right) // 2

        if nums[mid] == target:
            return mid


        if nums[mid]<target:
            left = mid + 1 
        else: right = mid - 1

    return -1


##Exercise 2 — Reverse a Linked List

class ListNode:
    def __init__(self, value=0, next_node=None):
        self.value = value
        self.next = next_node

def reverse_linked_list(head: ListNode | None) -> ListNode | None:
    """
    Reverse a singly linked list and return its new head.
    """    
    if head is None:
        return None

    prev = None
    curr = head
    while curr is not None: 

        temp = curr.next 
        curr.next = prev
        prev = curr
        curr = temp
        

    return  prev



import heapq


def top_k_frequent(nums: list[int], k: int) -> list[int]:
    """
    Return the k most frequent values.

    Return an empty list when k <= 0.
    The returned order does not matter.
    """
    ##store the pairs first: counts contain the number itself and the frequency of that number
    if k<=0:
        return []

    if not nums:
        return "No list inserted."
    
    counts = {}
    for num in nums:
        counts[num] = counts.get(num, 0) + 1
    
    min_heap = []
    ##iterate through counts and maintain heap size:

    for num, freq in counts.items():
        heapq.heappush(min_heap, (freq, num))
        if len(min_heap) > k:
            heapq.heappop(min_heap)

    return [num for freq, num in min_heap]


##Exercise 4 — Binary Tree Level Order


##This is assuming every node always have two children??

from collections import deque

class TreeNode:
    def __init__(self, value=0, left=None, right=None):
        self.value = value
        self.left = left
        self.right = right

def level_order(root: TreeNode | None) -> list[list[int]]:
    """
    Return tree values grouped by depth.
    """

    if not root:
        return []

    result: list[list[int]] = []

    queue = deque([root])

    while queue: 

        level_size = len(queue)

        ##initiate a current_level for recording each level's nodes separately

        current_level: list[int] = []

        ##this for loop is for separating each layer; 
        # since you only add the available nodes in each layer, 
        # it will always popleft() however many nodes you add in the previous iteration

        for num in range(level_size):

            node = queue.popleft()

            current_level.append(node.value)

            if node.left is not None:
                queue.append(node.left)
            if node.right is not None:
                queue.append(node.right)

        result.append(current_level)

    return result









    




