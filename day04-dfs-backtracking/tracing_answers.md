1. Retrieval test
Answer without notes:
1. What structure does recursive DFS implicitly use? recursion 
"1. 
	• The call stack (function call stack). Recursion is the technique, while the call stack is the underlying data structure Python automatically uses to keep track of active function calls.
"
2. What does BFS use? queue or heap
"2. 
	• Queue (specifically a FIFO queue, like collections.deque in Python). A heap (priority queue) is used for Dijkstra's algorithm on weighted graphs, whereas standard BFS uses a plain queue.
"
3. Why does BFS mark nodes visited when enqueuing? to ensure other nodes that can lead to the same node doesn't visit the same node twice
4. Why is DFS not guaranteed to find the shortest unweighted path? because it will go all the way to the end of a branch first before returning/or hit some condition to return 
5. What does return False inside a loop do? it return False and breaks out of the loop 
6. What does this line do?

if dfs(neighbor):
    return True

It means that if the neighbor nodes/graphs exists and can be traversed to the end, return True? 

"1. 
	• It means if the recursive call dfs(neighbor) succeeds in finding the target/base case (returning True), immediately propagate True upward and stop searching other neighbors (short-circuiting).  
"