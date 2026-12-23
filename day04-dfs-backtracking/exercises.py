##Exercise 1 — Number of Islands

def count_islands(grid: list[list[str]]) -> int:
    """
    Return the number of connected groups of "1" cells.

    Cells connect vertically or horizontally.
    """

    if not grid or not grid[0]:
        return 0

    rows = len(grid)
    cols = len(grid[0])

    visited = set()

    directions = [
        (1, 0),
        (-1, 0),
        (0, 1),
        (0, -1),
        ]

    islands = 0

    def dfs(row: int, col: int):

        #base case: reach edges or "0"

         # 1. Check out-of-bounds FIRST, then water, then already visited
        if (
            row < 0
            or row >= rows
            or col < 0
            or col >= cols
            or grid[row][col] == "0"
            or (row, col) in visited
        ):
            return

        ##do I need to put a bracket around these coordinates? 

        visited.add((row,col))

        for dr, dc in directions:
            next_row, next_col = row + dr, col + dc

            dfs(next_row, next_col)

        


    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1" and (r, c) not in visited:
                islands += 1      # Found a brand-new island!
                dfs(r, c)         # Mark all land cells connected to it

    return islands



##Exercise 2 — Word Search

def word_exists(board: list[list[str]], word: str) -> bool:
    if not board or not board[0] or not word:
        return False

    rows, cols = len(board), len(board[0])
    current_path = set()
    directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]

    def dfs(row: int, col: int, word_index: int) -> bool:
        # 1. Success base case: matched every character in word!
        if word_index == len(word):
            return True

        # 2. Failure base case: out of bounds, wrong letter, or already in current path
        if (
            row < 0
            or row >= rows
            or col < 0
            or col >= cols
            or board[row][col] != word[word_index]
            or (row, col) in current_path
        ):
            return False

        # 3. Choose: mark current cell as part of this path
        current_path.add((row, col))

        # 4. Explore: if ANY of the 4 directions succeeds, bubble True up immediately
        for dr, dc in directions:
            if dfs(row + dr, col + dc, word_index + 1):
                return True

        # 5. Unchoose (Backtrack): unmark current cell so other paths can reuse it
        current_path.remove((row, col))
        return False

    for r in range(rows):
        for c in range(cols):
            if board[r][c] == word[0] and dfs(r, c, 0):
                return True

    return False
         

