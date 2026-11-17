matrix = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

flatten = [num for row in matrix for num in row]

print(flatten)

matrix2 = [
    [1, 2, 3],
    [4, 5, 6],
    [7, 8, 9]
]

even_flatten = [num for row in matrix2 for num in row if num%2 == 0]

print(even_flatten)

# Question 2
# Extract all numbers greater than 5 from [[1, 6, 3], [8, 2, 9], [4, 7, 5]].

lists = [[1, 6, 3], [8, 2, 9], [4, 7, 5]]

result = [num for row in lists for num in row if num > 5]

print(result)

#Suppose we want to create a 3×3 matrix.

matrix = [[(row*3 + num + 1) for num in range(0,3)] for row in range(0,3)]
print(matrix)