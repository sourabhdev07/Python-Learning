case = int(input("type input"))

print("case" , case)
print("case-tyep" , type(case))

match case:
    case 1:
        print("monday")
    case 2:
        print("Tuesday")
    case 3:
        print("Wednesday")
    case _:
        print("Invalid Output")