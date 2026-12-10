Part A — Day 2 retrieval
Time: 10 minutes. No notes.

Answer in notes.md:
1. “Have I encountered this value before?” usually suggests which structure? set? 
" Use a set when you only need a yes/no existence check ("have I seen this?"), and upgrade to a dict (hash map) when you also need to attach metadata to that value (like its index or frequency count)."
2. What do left and right represent in two-pointer palindrome checking? left is the pointer starting from index 0 while right is the pointer starting backwards from index len(array)-1
"• they represent the two opposite ends of the remaining unverified inner section of the string, moving inward until they meet (left >= right).
"
3. What does a sliding window represent? the set of objects currently satisfying some condition, which can change in length 
4. Why does longest unique substring need while duplicate exists instead of if duplicate exists? because by using while, the condition has to be fulfilled (all duplicates removed) before it can break out of the while loop, but if duplicate exists can only remove one character, not all 
"•  Specifically, if only pops a single character from left, which fails whenever the duplicate character isn't sitting at the very front of the window (e.g., "ab" + 'b').
"
5. Why can a sliding-window algorithm containing nested loops still be \(O(n)\)? because every operation happens linearly, like you remove duplicates before adding new characters, its not concurrent 
"• The Real Reason (Amortized Work): Because left only ever moves forward and never resets to 0. Across the entire execution of the algorithm, right advances n times (adding at most n elements) and left advances at most n times (removing at most n elements). Total operations across both loops combined are at most 2n, which simplifies to O(n).
"
6. What is the difference between a contiguous substring and a subsequence?  subsequence are strings that have same characters as the orginal string but interspersed with other characters while substring is exactly the same characters and length as the original string 

"
	• Contiguous Substring: A slice of adjacent, uninterrupted characters taken from the original string without skipping any characters in between (e.g., "bcd" in "abcde").
	• Subsequence: Characters selected from the original string in the same relative left-to-right order, where you are allowed to skip/delete characters in between (e.g., "ace" in "abcde" is a subsequence, not a substring).
"
Complete:
Hash map state: Stores previously visited elements as keys mapped to their metadata 
Two-pointer invariant: • Every element strictly outside the pointers (< left and > right) has already been verified to satisfy the condition (e.g., matches its symmetric counterpart), so only the inner range [left, right] remains to be checked.
Sliding-window invariant: • The contiguous range [left, right] always represents a valid window satisfying the problem's constraint (e.g., zero duplicate characters) at the end of every iteration, before updating the best result.
