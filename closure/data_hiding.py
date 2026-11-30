def create_account(initial_amount):
    
    balance = initial_amount
    
    def deposit(amount):
        nonlocal balance        
        balance += amount        
        return balance
    
    def get_balance():        
        return balance
    
    
    return deposit , get_balance


deposit , get_balance = create_account(5000)

print(get_balance())    
deposit(1000) 
print(get_balance())    
    
 
    