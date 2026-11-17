class MyNumbers :
    
    def __iter__(self):
        self.num = 1
        return self
    
    def __next__(self):
        if self.num <= 10:
            result = self.num
            self.num += 1
            return result
        else:
            raise StopIteration
        
numbers = MyNumbers()

iterator = iter(numbers)

# for num in iterator:
#     print(num)

# Q2 – Intermediate
# Create a custom iterator that returns only even numbers from 2 to 10.  

class EvenNumbers:
    
    def __iter__(self):
        self.num = 2
        return self
    
    def __next__(self):
        if self.num <= 10:
            result = self.num
            self.num += 2
            # if result%2 == 0:
            return result
            
        else:
            raise StopIteration
        
even = EvenNumbers()

iterator = iter(even)

for num in iterator:
    print(num)        