Write the answers in day02-linear-patterns/notes.md.
1. What is returned when a function reaches its end without executing return? None
2. What does continue stop? stop the current iteration of the loop, skips any remaining code below it inside that iteration,and jumps straight to the next iteration
3. What does break stop? stop the whole loop at the current iteration and break out of the loop
4. What does return stop? stop the whole function and sends a value back to the caller, if there is any
5. Why can return inside a loop accidentally process only one element? if the return is indented inside the loop body, so it will only processs the first element 
6. Explain mutation versus rebinding.  mutation means directly change the object itself and any other variable pointing to that same object will see the change. Rebinding points an existing variable name to a brand-new or different object in memory using = (e.g., nums = ), leaving the original object untouched.
7. Why can this produce UnboundLocalError? because the count is global variable at first but the increase() function tries to call count which it will now see as a local variable
"• because count += 1 is an assignment (count = count + 1), Python classifies count as a local variable across the entire increase() function at compile time, so reading count on the right side fails before a local value has been assigned."

count = 0

def increase():
    count += 1


Then recreate yesterday’s function from memory:

def first_duplicate(nums: list[int]) -> int | None:

    duplicate = set()
    for num in nums:
        if num in duplicate:
            return num
        duplicate.add(num)

    return None
