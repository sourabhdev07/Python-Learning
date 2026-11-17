result = {num:num**2 for num in range(1,6)}
print(result)


names = ["Sourabh", "Abhishek", "Rahul"]
ages = [25, 24, 26, 3]

result = { name : age for name in names for age in ages}
# by the help of zip()
result1 = { name : age for name , age in zip(names , ages)}
print(result)
print('zip', result1)


students = {
    "Sourabh": 75,
    "Abhishek": 35,
    "Rahul": 80,
    "Aman": 40
}

passed = {name : marks for name , marks in students.items() if marks >= 40}

print(passed)

#convert all student names to uppercase.

upper_name = {name.upper() : marks for name , marks in students.items() }

print(upper_name)
