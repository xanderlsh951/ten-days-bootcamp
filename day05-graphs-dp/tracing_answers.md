Trace 2 — Small DP table
Use:
text1 = "abc"
text2 = "ac"

Complete:
dp[i][j]	Character comparison	Formula	Value
dp[2][1]	c vs c (match)		1 + dp[3][2]
dp[2][0]	c vs a (mismatch)   max(dp[3][0], dp[2][1])	
dp[1][1]	b vs c (mismatch)	max(dp[2][1], dp[1][2])	
dp[1][0]	b vs a (mismatch)   max(dp[2][0], dp[1][1])
dp[0][1]	a vs c	(mismatch)  max(dp[1][1], dp[0][2])
dp[0][0]	a vs a (match)      1 + dp[1][1]
Then answer:
1. Why is the table one row and one column larger? because in the loop, need to add the previous value of the diagonal indexes(which is one row and column larger)
"Right—mostly for boundary sentinels (0), not just "adding diagonal." When i == m or j == n, one suffix is empty, so lcs = 0. Having row m and col n pre-filled with 0 avoids out-of-bounds if checks."
2. Why is it filled backward? it can always end at dp[0][0]?
"Because dp[i][j] depends on i + 1 and j + 1 (down, right, down-right). Going backward guarantees dependencies are ready so the answer lands at dp[0][0]."
3. What does dp[0][0] mean? reached the first letters of both strings; comparison ended, so it must already add up the longest substring length 
"Not "reached the start of both strings"—it is the LCS length of the full suffixes text1[0:] and text2[0:], which is the whole problem. Also, watch your terminology: subsequence (non-contiguous allowed), not substring (must be contiguous)."
4. Why does the mismatch case use max? because it will compare the largest length from each loop and only choose the longest (but isn't this method always reach the longest substring naturally?)
"You can't match text1[i] and text2[j], so you branch: skip text1[i] (dp[i+1][j]) or skip text2[j] (dp[i][j+1]) and take the better branch. It does not automatically produce the longest substring—a substring resets on mismatch, whereas LCS carries the best prefix/suffix score forward."
5. Why is comparing only aligned indices insufficient? (because same letters doesn't align of course, substring doesn't care about continueous matching )
"Good instinct on non-contiguity, but the sharper reason is shifts/insertions/deletions: "aXXbc" and "abc" share "abc" even though indices stop lining up after 'a'."




Day 5 mastery test
Explain without notes:
1. Why are current_path and memo not interchangeable? current_path only records the current recursion so that cycle can be detected, but memo record the longest/fulfil conditions all the time
"current_path tracks active ancestors on the current call stack (cycle detection); memo caches the solved optimal result for a node/state across the whole run."
2. Why is a memoized task not automatically evidence of a cycle? different nodes can lead to the same edge (same dependencies, for example) 
"Reaching an already-computed node from another path means a shared dependency (DAG diamond), not a back-edge to an active ancestor."
3. What exactly does dfs(task) return?  return the value of the current depth-thread 
"Not just "current depth-thread"—it returns the earliest completion time (or minimum cost/time to finish task given its prerequisites, or -1 on a cycle)."
4. Why is the longest prerequisite chain selected? 
"Because independent prerequisites run in parallel; the whole task can't start until the slowest prerequisite finishes (durations[task] + max(prereq_times))."
5. Why should durations not be reversed? because the index match the tasks exactly
6. What does dp[i][j] mean in LCS? the current state of a certain iteration when looping through both words?
"It's not just "current loop iteration"—it's the LCS length of text1[i:] and text2[j:]."
7. How does dependency direction determine table-filling direction? table fill from the direction of prerequisite to dependency (opposite to recursion?)
"Flip the framing. Fill order follows the DAG dependency order (compute prerequisites/subproblems before dependents). In suffix LCS, dp[i][j] depends on i+1, j+1, so you iterate backward."
8. Why is LCS \(O(mn)\)? it is a double loop of both words, each word in the first has to loop through every word in the second
9. Why is dependency DFS \(O(V+E)\) with memoization? it's the total number of node and edge
10. What happens without memoization when multiple tasks share prerequisites? it can falsely detect cycle when there is not, treating visited and memo as the same thing? 
"Missing memoization mainly causes exponential recomputation (TLE) on diamond DAGs. False cycle detection happens if you leave nodes in visited without distinguishing visiting (on stack) vs done (finished)—or if you forget to remove from current_path on backtrack."