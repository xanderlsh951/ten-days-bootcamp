def valid_parentheses(text: str) -> bool:
    """
    Return True when every bracket is correctly matched.

    The input contains only:
    (, ), [, ], {, }
    """

    matching = {
    ")": "(",
    "]": "[",
    "}": "{",
    }

    currentstack = list()

    if not text:
        return True 

    for char in text: 

        ##the case for when starting with closing bracket or when bracket doesn't match top of stack 
        if char in matching:
            ##closing brackets first, cannot start with closing bracket since the stack is still empty
            if not currentstack or currentstack[-1] != matching[char]:
                return False
            currentstack.pop()
        else: 
            currentstack.append(char)

    return len(currentstack) == 0



print(valid_parentheses("()[]{}"))




##Exercise 2 — Days until warmer


def days_until_warmer(temperatures: list[int]) -> list[int]:
    """
    For each day, return how many days must pass before
    a warmer temperature occurs.

    Return 0 when no future warmer day exists.
    """

    answer = [0]*len(temperatures)
    stack = []


    ##always check first, before pushing new objects 
    for i, current_temp in enumerate(temperatures):


        while stack and current_temp > temperatures[stack[-1]]:
            prev_day = stack.pop()
            answer[prev_day] = i - prev_day

        stack.append(i)

    return answer


print(days_until_warmer([73, 74, 75, 71, 69, 72, 76, 73]))



#Exercise 3 — Shortest path through a grid

from collections import deque


def shortest_grid_path(grid: list[list[int]]) -> int:
    """
    Return the minimum number of moves from the top-left
    cell to the bottom-right cell.

    0 means open.
    1 means blocked.

    Movement is allowed up, down, left and right.
    Return -1 if no path exists.
    """

    if not grid or grid[0][0] == 1:
        return -1 

    if grid[len(grid)-1][len(grid[0])-1] == 1:
        return -1

    if grid[0][0] == 0 and len(grid) == 1 and len(grid[0]) == 1:
        return 0

    directions = [
    (1, 0),
    (-1, 0),
    (0, 1),
    (0, -1),
    ]

    ##queue track the state, so I need to define it: for travelling distane, use (0,0,0) meaning row,col,distance

    queue = deque([(0,0,0)])
    visited = {(0,0)}
    distance = 0

    while queue:
        row, col, distance = queue.popleft()

        if row == len(grid) - 1 and col == len(grid[0]) - 1:
            return distance
        
        ##find valid neighbors 

        i,j = 0,0

        for dr, dc in directions:
            next_row, next_col = row + dr, col + dc

            # 1. Check bounds FIRST, 2. Check open cell, 3. Check unvisited
            if (
                0 <= next_row < len(grid)
                and 0 <= next_col < len(grid[0])
                and grid[next_row][next_col] == 0
                and (next_row, next_col) not in visited
            ):
                visited.add((next_row, next_col))
                queue.append((next_row, next_col, distance + 1))
    return -1








           
            

            

        



    

    