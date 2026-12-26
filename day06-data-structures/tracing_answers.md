Exercise 1 — Binary Search
nums = [1, 3, 5, 7, 9, 11]
target = 9
Questions:
1. Why is left = mid dangerous? because if mid is not target, and target is bigger number than mid, the left pointer won't ever increase? infinite loop 
"Correct instinct, exact mechanism: You already checked nums[mid] != target, so mid is not the answer. If you set left = mid instead of mid + 1, the search interval can stop shrinking on a 2-element window (e.g. left = 4, right = 5, mid = 4 $\rightarrow$ left stays 4 forever), causing an infinite loop."
2. Why is failure returned after the loop? 
"Your sentence cut off ("when there's no ..."), so finish the thought: reaching the end of the loop means left > right, so the search space is empty—target cannot exist in nums, so return -1."
3. How many elements remain after each unsuccessful comparison? half of the original number
"Refine: Not "half of the original number" (which would be $n/2$ every time)—it's at most half of the current remaining window ($\approx \text{remaining} / 2$), because you discard mid plus one entire side." 
4. Why is the runtime \(O(\log n)\)? because as the number grows, the number of binary search steps is square root of number (or conceptually similar maths)
"Fix the math: $\sqrt{n}$ is not conceptually similar to $\log_2 n$.Each step divides the remaining search size by $2$:$$n \to \frac{n}{2} \to \frac{n}{4} \to \dots \to 1 \implies k \approx \log_2 n \text{ steps}$$For $n = 1{,}000{,}000$, $\log_2 n \approx 20$, whereas $\sqrt{n} = 1{,}000$."



Trace 2
Complete:
Iteration	previous	current	Saved next_node	Link changed
Start	None	1	—	—
1	1	2	2	1.next = None
2	2	3	3	2.next = 1
3	3	None	None	3.next = 2
Questions:
1. Why does the original head become the tail? because to reverse the whole linked list "Because in a reversed list, the first node (1) must end up at the back, and its .next pointer has to be rewired from 2 to None."
2. What must its final next value be? None
3. Why is the returned node previous, not current? because current is None (exit the loop), so returning current will return None 
4. What is the auxiliary-space complexity? O(1) You only hold a fixed handful of pointers (previous, current, next_node) regardless of list length.