from datetime import datetime, timedelta

# get year from user
while True:
    try:
        year = int(input("Enter a year (e.g., 2026): "))
        if 1 <= year <= 9998:
            break
        print("Please enter a year between 1 and 9998.")
    except ValueError:
        print("Invalid input. Please enter a valid integer year.")

# first day of the year
start_date = datetime(year, 1, 1)

# the day after the year
end_date = datetime(year + 1, 1, 1)

days = (end_date - start_date).days

print("there are " + str(days) + " days in " + str(year))