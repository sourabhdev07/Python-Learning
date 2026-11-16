import array

numbers = array.array('i', [50, 10, 40, 20, 30])

copy = numbers[:]
copy.append(44)
print(copy)
print(numbers)
print()