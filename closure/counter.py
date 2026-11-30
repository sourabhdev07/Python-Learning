def create_counter():
    
    count = 0
    
    def increment():
        
        nonlocal count
        count += 1
        return count
    
    return increment

increment1 = create_counter()
increment2 = create_counter()

print(increment1())
print(increment1())
print("inc",increment2())
print(increment1())
print("inc",increment2())