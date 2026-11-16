import datetime

birth_date = datetime.date(2000 , 6 , 13)
today = datetime.date.today()

age = today.year - birth_date.year
days = today - birth_date

if (birth_date.month , birth_date.day) > (today.month , today.day): #lexicographical comparison
    age -= 1

print(age)


    