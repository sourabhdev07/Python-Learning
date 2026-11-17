numbers = [10 , 20 , 30]

my_iterator = iter(numbers) # convert iterable to iterator

# print(next(my_iterator))
# print(next(my_iterator))
# print(next(my_iterator))
# print(next(my_iterator)) # Raises a StopIteration exception because no elements remain.

numbers = [10, 20]

iterator = iter(numbers)

while True:
    try:
        num = next(iterator)
        print(num)
    except StopIteration:
        break 