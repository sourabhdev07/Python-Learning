import array

numbers = array.array('i', [12, 45, 7, 89, 23])

largest = numbers[0]

for num in numbers:
    if largest < num:
        largest = num
        
print(largest)