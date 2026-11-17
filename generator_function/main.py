# it return the value by the help of yield
# this type function does return all value at once 

def num():
    
    for i in range(1,11):
        yield i
        
        
# for i in num():
#     print(i)
    
numbers = num()
        
# print(next(numbers))        
# print(next(numbers))        

# Q2 – Intermediate: Create two generators:
# - even_numbers() → yields 2, 4, 6.
# - odd_numbers() → yields 1, 3, 5.
# Create a third generator called combined() that uses yield from to combine both.    

def even_numbers():
    yield 2
    yield 4
    yield 6
    
def odd_numbers():
    yield 1
    yield 3
    yield 5
    
def combined():
    yield from even_numbers()
    yield from odd_numbers()
    
# for num in combined():
#     print(num)        
        
        
data = [[1, 2], [3, 4], [5, 6]]
        
def flatten(item):
    
    for arr in item:
        yield from arr

flat = flatten(data)   

for i in flat:
    print(i)         
