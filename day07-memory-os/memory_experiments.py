##Experiment 1

values = [1, 2, 3]
other = values

print(id(values))
print(id(other))
print(values is other)

other.append(4)

print(values)
print(other)


##Experiment 2

values = [1, 2, 3]
other = values

other = other + [4]

print(values)
print(other)
print(values is other)


##Experiment 3

original = [[1, 2], [3, 4]]
copied = original[:]

copied.append([5, 6])
copied[0].append(99)

print(original)
print(copied)