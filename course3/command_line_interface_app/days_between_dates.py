import sys
from datetime import datetime, date

args = sys.argv

if len(args) != 3:
    print("请用python3 script_name MM-DD-YYYY MM-DD-YYYY 在控制台执行")
else:
    start_date_str = args[1]
    end_date_str = args[2]
    
    start_date = datetime.strptime(start_date_str, "%m-%d-%Y")
    end_date = datetime.strptime(end_date_str, "%m-%d-%Y")
    
    print(f"两个日期之间相差 {(end_date - start_date).days}天")
