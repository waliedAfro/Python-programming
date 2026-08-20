"""
datetime Module (Dates and Times)
Handles dates, times, timezones, and duration calculations.
"""

from datetime import datetime, timedelta

# Get current timestamp
now = datetime.now()

# Format dates to string (strftime) and parse string to date (strptime)
formatted_date = now.strftime("%Y-%m-%d %H:%M:%S")
print(formatted_date)

parsed_date = datetime.strptime("2026-08-19", "%Y-%m-%d")
print(parsed_date)

# Date arithmetic using timedelta
future_date = now + timedelta(days=7)

print(future_date)