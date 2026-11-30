from functools import wraps

def log_auth(fun):
    @wraps(fun)
    def wrapper(user , *args , **kwargs):
        print(f"{fun.__name__} and user name :- {user.get('name')}")
        result = fun(user, *args , **kwargs)
        return result
        
    return wrapper   


def authenticator(fun):
    @wraps(fun)
    def wrapper(user , *args , **kwargs):
        if not user.get("is_authenticated"):
            print(f"[AUTH-ERROR] access denied , {user.get("name")}")
            return {"status":401 , "message" : "Access Denied"}
        
        print(f"[AUTH-SUCCESS] access granted" , {user.get('name')})
        return fun(user, *args, **kwargs)
    return wrapper    



@log_auth
@authenticator
def get_balance(user):
    print(f"[DB] - {user['name']} ka balance fetch ho rha h")
    return {"status":200 , "balance": "Rs. 15000000/-"}


guest_user = {"name": "Rahul", "is_authenticated": False}
print("Response 1:", get_balance(guest_user))

print("-" * 40)

# Case 2: Authorized User
logged_in_user = {"name": "Sourabh", "is_authenticated": True}
print("Response 2:", get_balance(logged_in_user))
    
        
    
