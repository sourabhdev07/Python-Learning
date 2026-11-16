import datetime

date = datetime.date(2026 , 12 , 4)
time = datetime.time(9,15,30)

print(date.strftime("%d-%m-%Y")) # - 04-12-2026 (Format the date as DD-MM-YYYY.)
print(date.strftime("%B %d, %Y")) # December 04, 2026 (Display the full month name followed by day and year.)
print(date.strftime("%A")) #Display the weekday name.

print(time)
print(time.strftime("%I:%M:%S %p"))