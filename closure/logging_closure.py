def create_logger(module_name):
    
    def log(message):
        print(f"{module_name}-{message}")
        
    return log

auth_logger = create_logger("AUTH")
payment_logger = create_logger("PAYMENT")

auth_logger("user login")
payment_logger("payment successfully")    