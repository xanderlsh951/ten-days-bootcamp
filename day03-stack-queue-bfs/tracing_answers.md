Part B — Stack fundamentals
A stack follows:
Last In, First Out — LIFO

Python normally uses a list:
stack = []
stack.append("A")
stack.append("B")
stack.append("C")

latest = stack.pop()


latest becomes "C".

A stack is useful when the newest unresolved item must be handled first:
- matching brackets;
- undo operations;
- function calls and recursion;
- next greater element;
- next warmer temperature;
- DFS.



Part C — Monotonic stacks
A monotonic stack stores items in a controlled increasing or decreasing order.

For Daily Temperatures, the stack holds indices of days that are still waiting for a warmer future temperature.
temperatures = [73, 74, 71, 75]

Initially:
answer = [0, 0, 0, 0]
stack = []

Why store indices?
Suppose day 0 has temperature 73, and day 1 has 74.

The waiting time is:
current_index - previous_index
1 - 0 = 1

Storing only 73 would lose the position needed to calculate that distance.
Monotonic-stack invariant
The stack contains unresolved indices whose temperatures are in non-increasing order from bottom to top.

When the current temperature is warmer than the temperature at the stack’s top:
1. Pop the unresolved index.
2. Calculate how many days it waited.
3. Store that value in answer.
4. Continue checking the new top.
The repeated checking requires while, not if.
Trace 1 — Daily Temperatures
Trace:
temperatures = [73, 74, 71, 75]


Complete in tracing_answers.md:
Current index	Temperature	Stack before	Popped indices	Answer changes	Stack after
0	73				[]                         None            None                 [0]
1	74				[0]                        0               1-0=1                  [1]  
2	71				[1]                        None             None             [1,2]
3	75				[1,2]                       2,1             3-1=2                 [3]
                                                                3-2=1

Then answer:
1. Why does index 3 potentially resolve several previous days? because it's the highest temperature out of all, it can pop every item in the temperature stack
2. Why does the algorithm require while? Since need to keep searching to the right of the next warmer temperature than the current index until it hits 
"• Watch out for phrasing: "searching to the right" sounds like looking forward in the array, whereas the while loop actually looks backward through the stack to pop all previously unresolved cooler days (not just one, which is what an if would do).""
3. What do indices remaining in the stack mean after the loop? means no future days have higher temperatures  than current days? 
4. Why is the total runtime \(O(n)\), despite the nested while? Pushing and popping a single item are \(O(1)\) (constant time) operations, not linear. The total runtime is \(O(n)\) (linear) because across the entire loop, each of the n indices can be pushed at most once and popped at most once (at most 2n total operations).



Part E — The BFS skeleton
Understand this before implementing:
queue = deque([starting_state])visited = {starting_position}while queue:    current_state = queue.popleft()    if current_state is the target:        return result    for neighbor in valid_neighbors:        if neighbor not in visited:            visited.add(neighbor)            queue.append(neighbor)return failure_value


Why mark visited when enqueuing?
Suppose two cells both point to the same neighbor.

If you wait until that neighbor is removed from the queue, both cells may enqueue it:
Parent A enqueues X
Parent B also enqueues X

Marking it when added ensures:
Each position enters the queue at most once.

Why is failure returned after the loop?
while queue:    ...return -1


If return -1 were inside the loop, the function could give up after processing only one position.

After the loop, an empty queue means:
Every reachable position has been processed and none was the destination.

Part F — BFS trace
Consider:
0 = open
1 = blocked

grid = [    [0, 0, 1],    [1, 0, 0],    [0, 0, 0],]


Start:
(0, 0)

Target:
(2, 2)

Allowed movement:
up, down, left, right

Initial state:
queue = deque([(0, 0, 0)])visited = {(0, 0)}


Trace 2 — Complete the BFS table
Removed state	Valid new neighbors	Queue afterward	Visited afterward
(0, 0, 0)			(0,1)            [(0, 1, 1)]     {(0, 0), (0, 1)}
[(0, 1, 1)]         (1, 1)             [(1, 1, 2)]  {(0, 0), (0, 1), (1, 1)}
(1, 1, 2)           (1, 2)              [(1, 2, 3)] {(0, 0), (0, 1), (1, 1), (1, 2)}
(1, 2, 3)           (Target reached! Return 3) []   {(0, 0), (0, 1), (1, 1), (1, 2)}

			
			
			


Questions:
1. What does the third value in (row, col, distance) mean? It represents the shortest number of moves (edges/steps) taken from the starting cell (0, 0) to reach (row, col).
2. When a neighbor is added, what distance should it receive? distance + 1 
3. Why is the starting distance 0, not 1? because distance calculates in between cells, not the cells themselves
4. At what point can the function safely return the distance? when reach the target
"4. The very moment (row, col) equals the target destination (either immediately when popped from the front of the queue, or right as it is discovered as a valid neighbor). Because BFS explores strictly in increasing order of distance (0, 1, 2, ...), the first time the target is reached is mathematically guaranteed to be the shortest path."
5. What should happen if the start is blocked? If grid[0][0] == 1 (or if the target cell itself is 1, or the grid is empty), return -1 immediately at the very top of the function before initializing the queue, because no valid path can even begin.
6. What should happen for the grid [[0]]? the start is already the target (0,0), so return 0 



Part H — Pattern-recognition test
Choose from:
ordinary stack
monotonic stack
queue/BFS
DFS
heap

1. Check whether brackets are properly nested. ordinary stack
2. Find the next greater value to the right.  monotonic stack
3. Find the shortest route through an unweighted maze.queue/BFS
4. Always retrieve the smallest available task.monotonic stack
5. Explore every cell in one connected island. DFS
6. Process employees level by level in an organization chart. queue/BFS
7. Implement an Undo button. ordinary stack




Part I — Return-mechanics test
Consider:
def search(grid):
    queue = deque([(0, 0, 0)])

    while queue:
        row, col, distance = queue.popleft()

        if (row, col) == target:
            return distance

        for neighbor in neighbors:
            if valid(neighbor):
                queue.append(neighbor)

        return -1


Questions:
1. What is wrong with the indentation? return -1 should be one nested higher
2. How many queue entries might be processed? might be exponential because there's no visited set.
3. Where should return -1 be placed? inside search function itself
4. Does break have the same effect as return distance here? no 
5. If break is used, what must happen afterward? return distance outside the loop, like an if... else statement 