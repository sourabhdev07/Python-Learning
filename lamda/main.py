## lambda function is an small anonymous function without regular name 
## it only contain one expression  

# square
add = lambda x : x*x
print(add(3))

#even & odd

even_odd = lambda x : "Even" if x%2 == 0 else "Odd"
print(even_odd(3))
print(even_odd(20))