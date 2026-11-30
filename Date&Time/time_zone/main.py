from datetime import datetime , timezone , timedelta

# naive_time = datetime.now()

# print(naive_time.tzinfo) # return None

# aware_time = datetime.now(timezone.utc)

# print(aware_time)
# print(aware_time.tzinfo)

ist_time = timezone(timedelta(hours=5 , minutes=30) , name="IST")

utc_now = datetime.now(timezone.utc)

ist_now = utc_now.astimezone(ist_time)

print(ist_now)
print("ist_time", ist_time)
print(ist_now.utcoffset())
print("UTC Time:", utc_now.strftime("%d-%m-%Y %H:%M:%S %Z"))
print("IST Time:", ist_now.strftime("%d-%m-%Y %H:%M:%S %Z"))
print("IST Offset:", ist_now.utcoffset())