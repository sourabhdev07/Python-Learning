# def add(a , b):
#     """Return the sum of a and b
    
#     >>> add(2,3)
#     5
#     >>> add(3,6)
#     9
#     >>> add("sourabh" , "namdev")
#     'sourabhnamdev'
#     """
    
#     return a + b
   

# if __name__ == "__main__":
#     import doctest
#     doctest.testmod()    
    
# # print(add.__doc__)    
    
def multiply(a ,b):
    """ Multiplication Function
    
    >>> multiply(4,5)
    20
    
    >>> multiply(3,7)
    21
    """    
    return a*b 


def greet():
    """
    >>> greet()
    Hello Sourabh
    """
    print("Hello Sourabh")
    
    
def get_discount(price, percentage):
    """
    
    >>> get_discount(1000,10)
    900.0
    
    >>> get_discount(500, 20)
    400.0
    """
    
    return price - (price * percentage / 100)    
    

if __name__ == "__main__":
    import doctest
    doctest.testmod()
      

    