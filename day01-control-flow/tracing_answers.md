# Day 1 — Tracing Answers

## Trace 1 — Return placement

```python
def first_positive(nums):
    for number in nums:
        if number > 0:
            return number
        return None

print(first_positive([-5, -2, 8]))

##For every trace, answer:
1. What is printed or what error occurs? None
2. Why?  because return None will stop the for loop at the first iteration, and if it isn't positive, it will immediately return None without checking the other numbers 
3. Which line controls that outcome? 
return None
4. How many numbers are examined? one number 
5. Where should return None be placed? outside the for loop




## Trace 2 — Missing return
def collect_even(nums):
    result = []

    for number in nums:
        if number % 2 == 0:
            result.append(number)

answer = collect_even([1, 2, 3, 4])
print(answer)


Questions:
- What is printed? Nothing? 
- Is result lost completely, or did the function simply fail to send it back? fail to send it back 
- What line is missing? return result 


## Trace 3 — continue, break, and accumulation

def calculate(nums):
    total = 0

    for number in nums:
        if number < 0:
            continue

        if number == 10:
            break

        total += number

    return total

print(calculate([2, -5, 3, 10, 100]))   


Also list what happens during each iteration.
When number is 2, total = 2
When number is -5, skip through this 
When number is 3, total = 2 + 3 = 5 
When number is 10, break out of the loop

so, will print 5






## Trace 5 — Rebinding

def replace_values(values):
    values = [100, 200]
    return values

numbers = [1, 2, 3]
answer = replace_values(numbers)

print(numbers)
print(answer)
print(numbers is answer)


Explain why this differs from Trace 4.
## The "values" variable is reassigned with the new list, although originally it's for the old list "numbers". Since it's a new list, the "numbers" variable is not touched 


## Trace 6 — Scope error

total = 10

def add(number):
    total += number
    return total

print(add(5))

Does this return 15? No, it crashes 
If not, what error category occurs? the total variable is defined outside the function
Why does Python treat total as local? because when executing the function, it automatically sees the total and registers it as local inside the function, but it hasn't been created yet inside the function
How could you redesign the function using a parameter and return value? Just put the total = 10 inside the function / or put the total as parameter of the function 




## Checkpoint 2 — Recursive return propagation

def total_depth(number):
    if number == 0:
        return 0

    child_result = total_depth(number - 1)
    return child_result + 1

answer = total_depth(3)
print(answer)



Complete the return sequence:

total_depth(0) returns 0 
total_depth(1) returns 1
total_depth(2) returns 2
total_depth(3) returns 3


##What exactly does child_result + 1 represent?
##t represents the returned result from the current recursion to the previous recursion but plus 1, so it will keep adding back up to the original number 
