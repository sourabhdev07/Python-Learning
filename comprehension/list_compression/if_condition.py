even_num = [ num for num in range(1,11) if num%2 == 0]

print(even_num)


# Example B: Filter names starting with S
# Extract names having more than 5 characters.
names = ["Sourabh", "Abhishek", "Sandeep", "Rahul"]
result = [name for name in names if name.startswith("S")]
result2 = [name for name in names if len(name) > 5]

print(result)
print(result2)

#Question 1
# Extract all numbers divisible by 5 from [10, 12, 15, 18, 20, 23, 25].
numbers = [10, 12, 15, 18, 20, 23, 25]
result = [num for num in numbers if num%5 == 0]
print(result)


#Create a list containing 'Even' or 'Odd' for numbers from 1 to 10.

result = ["Even" if num%2 == 0 else "Odd" for num in range(1 ,11)]

print(result)