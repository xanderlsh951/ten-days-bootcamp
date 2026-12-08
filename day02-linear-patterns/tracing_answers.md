# Day 2 — Tracing Answers

##Trace 1 - Two Sum

nums = [3, 2, 4]
target = 6

Then answer:
1. Why should seen map numbers to indices instead of merely storing numbers? make sure go through each number by positions
"• Because Two Sum requires you to return the indices (positions) of the two numbers, not the numbers themselves. Mapping number -> index in a dictionary (seen[num] = i) lets you look up the complement's exact index in O(1) time instead of searching the array again.
"
2. Why does checking before inserting matter for nums = [3, 3]? preventing a number from pairing with itself, since they are the same number
3. What is the time complexity? O(n)
4. What additional space is used? 
"O(n) auxiliary space, because in the worst case (when the valid pair is at the very end of the array, or no pair exists), the seen dictionary stores up to n - 1 (which simplifies to n) key-value pairs in memory."



##Trace 2 - Two Pointers
Two pointers are useful when:
- examining opposite ends;
- processing sorted data;
- comparing pairs;
- reversing or partitioning;
- narrowing a search region.
Invariant
Before each comparison:
Every relevant character outside the interval [left, right] has already been successfully matched.

Trace 2
Trace:
"0P"

Then trace:
"A man, a plan, a canal: Panama"

For at least the first five pointer movements, record:
left character	right character	Action
		


Possible actions:
skip left
skip right
compare and move both
return False


##Pattern 3: Sliding window

A sliding window tracks a contiguous portion of an array or string.

There are two main varieties:
Window	Typical use
Fixed size	Maximum sum of exactly k elements
Variable size	Longest/shortest region satisfying a condition


For longest substring without repeated characters:
text = "abba"

Use:
left  = beginning of the valid window
right = new character being considered

Window invariant
The substring text[left:right + 1] contains no duplicate characters after the window has been repaired.

Why while matters
Suppose the window is:
"ab"

and the next character is another b.

Removing only a does not remove the repeated b. The window must keep shrinking until the duplicate disappears.

Therefore:
while current_character in window:


is required—not simply:
if current_character in window:


Trace 3 — "abba"
Complete:
right	Character	Window before repair	Characters removed	Valid window after adding	Best
0	a				
1	b				
2	b				
3	a				


Then answer:
1. What does the set represent? the non-repeated characters
"• it represents the unique characters currently inside the active sliding window (between indices left and right inclusive)."
2. What does left represent? a pointer that keep traversing the string until the repeated character has been removed.
"left is the starting index (left boundary) of the current valid, duplicate-free window"
3. Why does left never move backward? because right has traversed all characters, so left's job is to only remove characters, there's no reason to traverse backward? 
"• ny window starting before the current left is guaranteed to still contain the duplicate character that just forced left to move forward! Moving left backward would immediately re-introduce an invalid duplicate into the window."
4. Although there is a loop inside a loop, why is the total complexity still \(O(n)\)? because right add newly discovered characters to the right while left remove all characters up until the repeated character, so every operation, there's no loops? 
The key to Question 4 is that each character is:
- added at most once;
- removed at most once.
"• 
	• Across the entire algorithm, right moves from 0 to n - 1 (at most n additions to the set), and left also moves from 0 to n - 1 (at most n removals from the set).
	• Therefore, the inner while loop executes at most n times in total across all iterations combined (n additions + n removals = 2n operations), which simplifies to O(n).
"





