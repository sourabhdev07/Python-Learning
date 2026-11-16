import array

numbers = array.array('i', [50, 10, 40, 20, 30])

sorted_list = sorted(numbers)

# Timsort Algorithm Chalana: Kyunki list ke paas Python ka fast 
# sorting algorithm (Timsort) built-in hota

print('sorted_list' , sorted_list)
sorted_array = array.array('i', sorted_list)

print("sorted_array" , sorted_array)
# print("sorted_array" , numbers*2) ## Does not support this type operation 