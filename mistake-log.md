## Trace 4 — Mutation

def add_value(values):
    values.append(4)
    return values

numbers = [1, 2, 3]
answer = add_value(numbers)

print(numbers)
print(answer)
print(numbers is answer)


Questions:
- What are the three outputs? [1, 2, 3], [1, 2, 3, 4], False
- Did the function create a new list? No 
- What does is test? are they the same list?


Mistakes: so, I was mistaken because numbers has changed to adding a 4 at the right end. so they should be the same 



##day02 mistakes 

##Exercise 1 — Two Sum


def two_sum(nums: list[int], target: int) -> list[int] | None:
    """
    Return the indices of two distinct elements whose sum equals target.

    Return None if no pair exists.
    """

    seen = {}

    result =  list()


    for number, val in enumerate(nums):
        complement = target-nums[number]
        if complement in seen:
            result.append(number,)
            return result
        seen[number] = val
    return None


    for this one, because I want to return index, so in the hashmap seen, I should assign the index as the value (Flip how I store the index and value of nums)



    
##Exercise 2 — Valid Palindrome

def is_clean_palindrome(text: str) -> bool:
    """
    Return True if text is a palindrome after ignoring
    non-alphanumeric characters and letter case.
    """

    if text is None:
        return True

    left=0
    right=len(text)-1

    while left<right:
        if not text[left].isalnum():
            left+=1
        if not text[right].isalnum():
            right-=1
        if (text[left] == text[right]) or (text[left].lower() == text[right]) or (text[left] == text[right].lower()):
            left+=1
            right-=1
        else: return False
    return True


print(is_clean_palindrome("A man, a plan, a canal: Panama"))

my mistake: 


Using if Instead of while to Skip Non-Alphanumeric Characters

• Your code:python
if not text[left].isalnum():
    left += 1
Use code with caution.
• The Bug: What if there are two non-alphanumeric characters in a row, like ": " in "canal: Panama"? An if statement only skips the : and moves left onto the space " ", and then immediately compares " " against "m" on the next line and falsely returns False!
• The Fix: Use while left < right and not text[left].isalnum(): so it keeps skipping until it lands on a real letter or number (and stops safely if left meets right).

3. Case Comparison Simplification

• Your code: if (text[left] == text[right]) or (text[left.lower()] == text[right]) or ...
• The Fix: Simply convert both sides to lowercase at once: if text[left].lower() != text[right].lower(): return False.


def is_clean_palindrome(text: str) -> bool:
    """
    Return True if text is a palindrome after ignoring
    non-alphanumeric characters and letter case.
    """

    if text is None:
        return True

    left=0
    right=len(text)-1

    while left<right:
        while left < right and not text[left].isalnum():
            left += 1
        while left < right and not text[right].isalnum():
            right -= 1
        if text[left].lower() != text[right].lower():
            return False
        
    return True


print(is_clean_palindrome("A man, a plan, a canal: Panama"))

the mistake: I create an infinite loop! I need 
left+=1
right-=1
right after 
if text[left].lower() != text[right].lower():
            return False




##mistakes in stack logic


first attempt: 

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

    for input in text: 
        
        ##cannot start with closing brackets 
        if input in matching:
            return False

         ##the latest in the stack, if matches with current input in the matching hashmap
        if matching[input]== currentstack[-1]:
            currentstack.pop()
        

        currentstack.append(input)


        
    if currentstack is not None:    
        return False
    else: return True




    ##Exercise 2 — Days until warmer


def days_until_warmer(temperatures: list[int]) -> list[int]:
    """
    For each day, return how many days must pass before
    a warmer temperature occurs.

    Return 0 when no future warmer day exists.
    """

    answer = [0]*len(temperatures)
    stack = []
    nextwarmer=1

    ##no, this logic is wrong

    for index, day in enumerate(temperatures):

        stack.append(index)


        while temperatures[nextwarmer]>stack[-1]:

            stack.pop()

            answer[index]=temperatures[nextwarmer] - temperatures[index]

            nextwarmer+=1





##Exercise 1 — Number of Islands

def count_islands(grid: list[list[str]]) -> int:
    """
    Return the number of connected groups of "1" cells.

    Cells connect vertically or horizontally.
    """

    if not grid:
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

    numberofisland = 0

    def dfs(row, col):

        #base case: reach edges or "0"

        if grid[row][col] == "0" or (0<=row<rows) or (0<=col<cols) or (row, col) in visited:
            return 1

        ##do I need to put a bracket around these coordinates? 

        visited.add((row,col))

        for dr, dc in directions:
            next_row, next_col = row + dr, col + dc

            numberofisland = dfs(next_row, next_col)

        return numberofisland


    for i,j in grid:
        if (i,j) not in visited:
            number += dfs(i,j)
        return number


dfs(0,0)






##Exercise 2 — Word Search 

def word_exists(board: list[list[str]], word: str) -> bool:
    """
    Return True if word can be formed from horizontally or
    vertically adjacent cells.

    A cell cannot be reused in the same path.
    """

    if not board or not board[0] or not word:
        return False

    rows = len(board)
    cols = len(board[0])

    current_path = set()

    directions = [
            (1, 0),
            (-1, 0),
            (0, 1),
            (0, -1),
            ]

    def dfs(row, col, word_index):
        while word_index < len(word):
            if(
                row<0 or
                row>=rows or 
                col<0 or
                col>=cols or
                board[row][col] != word[word_index] or
                (row,col) in current_path
            ):
                ##should be just return since I need to make sure all four paths is false to be completely false?
                return

            current_path.add((row,col))
            
            for dr, dc in directions:
                next_row, next_col = row + dr, col + dc
            
                dfs(next_row, next_col, word_index + 1)

                current_path.remove((next_row,next_col))
    return True

    for r in range(rows):
        for c in range(cols):
            if board[r][c] == word[0]:
                dfs(r,c,0)

    ##after trying all, cannot form the word, so return false
    return False
