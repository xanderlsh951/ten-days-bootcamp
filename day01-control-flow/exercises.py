"""
##Trace 1 

def first_positive(nums):
    for number in range(len(nums)):
        if nums[number] > 0:
            return nums[number]

    return None

print(first_positive([-5, -2, 8]))


##if I want to print out every positive and show None for negative number:

def check_positive(nums):
    result = []
    for number in range(len(nums)):
        if nums[number] > 0:
            result.append(nums[number])
        else: result.append("None")

    return result

print(check_positive([-5, -2, 8]))


##Trace 2 

def collect_even(nums):
    result = []

    for number in nums:
        if number % 2 == 0:
            result.append(number)
    return result
answer = collect_even([1, 2, 3, 4])
print(answer)


##Trace 3 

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


##Trace 4 

def add_value(values):
    values.append(4)
    return values

numbers = [1, 2, 3]
answer = add_value(numbers)

print(numbers)
print(answer)
print(numbers is answer) 



##Trace 5 

def replace_values(values):
    values = [100, 200]
    return values

numbers = [1, 2, 3]
answer = replace_values(numbers)

print(numbers)
print(answer)
print(numbers is answer)


## Trace 6 



def add(number):
    total = 10
    total += number
    return total

print(add(5))



total = 10

def add(total,number):
    
    total += number
    return total

print(add(total,5))



## Checkpoint 2 — Recursive return propagation


def total_depth(number):
    if number == 0:
        return 0

    child_result = total_depth(number - 1)
    return child_result + 1

answer = total_depth(3)
print(answer)

"""

def first_duplicate(nums: list[int]) -> int | None:
    """
    Return the first number encountered for the second time.
    Return None if every number is unique.
    """

    numberset = set()

    for number in nums:
        if number in numberset:
            return number 

        numberset.add(number)


    return None


answer = first_duplicate([2,1,3,4,5,0])
print(answer)