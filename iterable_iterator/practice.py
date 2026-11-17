# Q1 – Easy: Create a list containing 100, 200, 300. Convert it into an iterator and print all three values using next().

numbers = [100 , 200, 300]

iterator = iter(numbers)

print(next(iterator))
print(next(iterator))
print(next(iterator))

# Q2 – Intermediate: What will happen when you call next() four times on an iterator created from [1, 2, 3]? Explain the reason.

# Ans: It will throw the error named StopIteration it comes because the next value are not present and next in built method are passing empty argument.

# Q3 – Practical: Create an iterator from the string "PYTHON" and print each character using a while loop with next() and StopIteration.

string = "PYTHON"

iterator = iter(string)

while True:
    try:
        res = next(iterator)
        print(res)
    except StopIteration:
        break