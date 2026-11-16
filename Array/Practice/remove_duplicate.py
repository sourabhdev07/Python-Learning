import array

numbers = array.array('i', [10, 20, 10, 30, 20, 40])

unique = array.array('i') #== Create a empty array


for num in numbers:
    if num not in unique:
        unique.append(num)

print(unique)