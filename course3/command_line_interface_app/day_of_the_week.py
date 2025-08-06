import sys
from datetime import datetime

args = sys.argv

if len(args) != 2:
    print("Usage: python <script_name.py> MM-DD-YY")
else:
    date = args[1]
    
    week = datetime.strptime(date, "%m-%d-%Y").strftime("%A")
    print(f"The day of the week for {date} is {week}")
