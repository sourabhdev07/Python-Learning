# def greet():
#     print("Hello!! Sourabh")
    
# def decorator(fun):
    
#     def wrapper():
#         print("before fun execution")   
#         fun()
#         print("after fun execution") 
        
#     return wrapper


# result = decorator(greet)

# result()    


import gc
print(gc.get_threshold())   # aam taur par (700, 10, 10)
print(gc.get_count())       # abhi har generation me kitne objects hain