# start date , deadline , remaining

import datetime

project_start = datetime.date(2026, 11, 2)
today = datetime.date.today()

deadline = project_start + datetime.timedelta(days=30)

remaining = deadline - project_start
remaining_days = deadline - today

print("Project Start:", project_start)
print("Deadline:", deadline)
print("Duration:", remaining.days, "days")
print("Remaining Duration:", remaining_days.days, "days")