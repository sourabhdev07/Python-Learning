# Q1. Create a parameterized decorator named message_decorator(message). It should print the given message before executing the original function. Apply it with @message_decorator('Python Started') to start_learning().

def message_decorator(message):
    
    def decorator(main_fun):
        def wrapper():            
            print(f"{message}")
            result = main_fun()
            return result
        return wrapper
        
    return decorator



@message_decorator("Python Started")
def start_learning():
    print("Python Lesson - 1")
    
start_learning()   
    
    
    