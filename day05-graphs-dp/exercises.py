def earliest_task_completion(
    n: int,
    dependencies: list[list[int]],
    durations: list[int],
) -> int:
    """
    Return the minimum time needed to finish all tasks.

    Independent tasks can run simultaneously.
    Return -1 if the dependencies contain a cycle.
    """

    prerequisites = {task: [] for task in range(n)}

    for prerequisite, task in dependencies:
        prerequisites[task].append(prerequisite)

    currentvisit = set()

    # a variable to store the final minimum time for all tasks


    def dfs(node, dependencies, durations):

        # edge case:
        if node in currentvisit:
            return -1

        if not prerequisites.get(node, []):
            return durations[node]

        currentvisit.add(node)

        best_prereq = 0
        for neighbor in prerequisites[node]:
            currentime = dfs(neighbor, dependencies, durations)

            # set the case for when there's a cycle
            if currentime == -1:
                return -1
            best_prereq = max(best_prereq, currentime)

        currentvisit.remove(node)
        total = durations[node] + best_prereq
        
        return total

    mintimefinal = 0
    for task in range(n):
        if task not in currentvisit:
            finaltime = dfs(task, dependencies, durations)
            if finaltime == -1:
                return -1
            mintimefinal = max(mintimefinal, finaltime)

    return mintimefinal


##Exercise 2 — Longest Common Subsequence


def longest_common_subsequence(text1: str, text2: str) -> int:
    """
    Return the length of the longest subsequence shared
    by text1 and text2.
    """

    ##it's like the robber's problem; skip next house if it's next to each other

    def dfs(i: int, j: int) -> int:
        if i == len(text1) or j == len(text2):
            return 0

        if text1[i] == text2[j]:
            return 1 + dfs(i + 1, j + 1)

        return max(dfs(i + 1, j), dfs(i, j + 1))

    return dfs(0, 0)
                