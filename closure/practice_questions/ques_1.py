# Q1. Create a closure-based password checker. Outer function should remember a password. Inner function should accept an entered password and return 'Access Granted' or 'Access Denied'.


def password_checker(input):
    
    data = input
    
    def is_access_granted(password):  
        if data == password:
            return "Access Granted"
        else:
            return "Access Denied"
        
    return is_access_granted     


is_granted = password_checker("1234")

result = is_granted("1234")

print(result)

# Q2. Create a tax calculator using a closure. The outer function remembers the tax percentage; the inner function accepts a price and returns the price including tax. Create separate 5% and 18% tax calculators.

def tax_calculator(tax_percentage : int):
    
    percentage =  tax_percentage
    
    def calculate_tax(price : int):
        
        total = price + (price * percentage/100)
        
        return total
    
    return calculate_tax

calculate_tax_5 = tax_calculator(5)
calculate_tax_18 = tax_calculator(18)

result= calculate_tax_5(100)
result18= calculate_tax_18(100)

print(result)
print(result18)


# Q3. Create a function factory for greetings. The outer function remembers a language ('English' or 'Hindi'). The returned function accepts a person's name and generates the appropriate greeting.

def greetings(input_language):
    
    language = input_language
    
    def greet_message(name):
        
        if language == "English":
            return f"Hello!! {name}"
        elif language == "Hindi":
            return f"Namaste!! {name}"
        else:
            return "Language is not supported"

        
    return greet_message


greetings_in_hindi = greetings("Hindi")
greetings_in_English = greetings("English")

print(greetings_in_hindi("Sourabh"))
print(greetings_in_English("Sourabh"))
        
        
        