# List Comprehension is a shorter and cleaner way to create a new list from an existing iterable (list, tuple, string, range, etc.) 

# Practice 1 :

squ_num = [x*2 for x in range(1,11)]
print(squ_num)

# Practice 2 :

squ_num = [x**3 for x in range(1,6)]
print(squ_num)

# Practice 3 : 

names = ["sourabh" , "abhishek"]
upper_name = [name.upper() for name in names]
print(upper_name)