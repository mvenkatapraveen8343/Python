from datetime import date
today = date.today()
print("Today's date:", today)

specific_date = date(2004, 5, 1)
print("Specific date:", specific_date)

print("Year:", today.year)
print("Month:", today.month)
print("Day:", today.day)

print("Weekday (0=Monday, 6=Sunday):", today.weekday())
#Monday is 0
print("ISO Weekday (1=Monday, 7=Sunday):", today.isoweekday())
# Monday is 1

from datetime import time
specific_time = time(2, 30, 15) # 14:30:15 (2:30:15 PM)
print("Specific time:", specific_time)

print("Hour:", specific_time.hour)
print("Minute:", specific_time.minute)
print("Second:", specific_time.second)

from datetime import datetime
now = datetime.now()
print("Current date and time:", now)

specific_datetime = datetime(2004, 5, 1, 2, 30, 15)
print("Specific date and time:", specific_datetime)

print("Year:", now.year)
print("Month:", now.month)
print("Day:", now.day)
print("Hour:", now.hour)
print("Minute:", now.minute)
print("Second:", now.second)

formatted_date = now.strftime("%Y-%m-%d")
formatted_time = now.strftime("%H:%M:%S")
formatted_datetime = now.strftime("%d-%b-%Y %I:%M %p")
print("Formatted Date:", formatted_date)
print("Formatted Time:", formatted_time)
print("Formatted Date and Time:", formatted_datetime)

date_string = "16-02-2024 14:30"
parsed_date = datetime.strptime(date_string, "%d-%m-%Y %H:%M")
print("Parsed Date and Time:", parsed_date)

from datetime import timedelta
# Adding 7 days
future_date = today + timedelta(days=7)
print("Date after 7 days:", future_date)
# Subtracting 3 days
past_date = today - timedelta(days=3)
print("Date 3 days ago:", past_date)
# Adding 2 hours
future_time = now + timedelta(hours=2)
print("Time after 2 hours:", future_time)
