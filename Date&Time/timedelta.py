import datetime

today = datetime.date.today()
future_date = today + datetime.timedelta(days=7)
previous_date = today - datetime.timedelta(days=7)
next_week = today + datetime.timedelta(weeks=3)
joining_date = datetime.date(2026 , 11 , 2)
# next_year = today + datetime.timedelta(year=1)
difference = today - joining_date

print(today)
print(future_date)
print(previous_date)
print(next_week)
print(difference.days)  # .days -> whole day component of duration 
print(difference.seconds) # .seconds -> remaining seconds components
# print(next_year)


difference1 = datetime.timedelta(hours=25)

print(difference1.days)           # 1
print(difference1.seconds)        # 7200
print(difference1.total_seconds()) # 93600.0