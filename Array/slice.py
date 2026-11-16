import array

numbers = array.array('i', [10, 20, 30, 40, 50, 60])

sli = numbers[:3]   # Slice return the new array

# t = [(1,2) , (2, 2) , (3, 4) , (0,3)]
# t.sort(key=lambda x : x[1])
# print(t)

# print(sli)
# print(numbers[:3])
# print(numbers[2:])
# print(numbers[::2])
# print(numbers[::-1])
# print(numbers)

#=====
# Reversing an Array
# Method 1 :
numbers.reverse() #== it muted the original array
print(numbers)

# Method 2 :
# Using Slice

reversed_array = numbers[ : : -1]

print("reversed",reversed_array)
print("original",numbers)