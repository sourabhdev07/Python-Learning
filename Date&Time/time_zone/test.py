from datetime import datetime , timezone , timedelta

utc_time  = datetime.now(timezone.utc)

print(utc_time) 

ist_time = timezone(timedelta(hours=5 , minutes=30) , name="IST")

ist_now = utc_time.astimezone(ist_time)

print(ist_time)
print(ist_now)

print("UST TIme" , utc_time.strftime('%d-%m-%Y %H:%M:%S %Z'))
print("IST TIme" , ist_now.strftime('%d-%m-%Y %H:%M:%S %Z'))
print("UST Difference" , ist_now.utcoffset())