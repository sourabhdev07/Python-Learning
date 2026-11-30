# Q1. Create a function square() that returns the square of a number. Pass it as an argument to another function calculate() and print the result.


def square(num):
    return num**2

def calculate(fn , num):    
    def wrapper():
        # print("start")
        result = fn(num)
        return result
    
    return wrapper    
    
result = calculate(square , 7)
print(result())

# print(result(2))
# print(result(3))
    
    
# Q.2 Create a decorator named welcome_decorator. It should print 'Welcome to Python' before executing the original function. Apply it using @ syntax to a function named start_learning().  


def welcome_decorator(fun):
    
    def wrapper():
          print("Welcome to Python")
          fun()
          
    return wrapper

@welcome_decorator
def start_learning():
    print("Sourabh!!")     
    
start_learning()     


# Q3. Create a decorator named logging_decorator. It should print the original function's name before and after execution. Apply it to two different functions: login() and logout().

def logging_decorator(fun):
    
    def wrapper():
        print("Start Function", fun.__name__)
        print("Start Function doc", fun.__doc__)
        fun()
        print("Ending Function" , fun.__name__)
        print("Ending Function doc", fun.__doc__)
        
    return wrapper


@logging_decorator
def login():
    """ this is login"""
    """ this is doc login"""   
    print("Login Module") 
    
@logging_decorator    
def logout():
    print("Logout Module")      
    
login()
logout()   


# Q4. Create a decorator named message_decorator. Apply it to a function greet() that accepts a name parameter. First try without modifying wrapper(). Observe the error and explain why it happens. Don't fix it yet. 


def message_decorator(fun):
    
    def wrapper():
        fun() 
    
    return wrapper

@message_decorator
def greet(name):
    print(f"Hey!! {name}")
    

greet("Sourabh")    
         