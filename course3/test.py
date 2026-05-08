from datetime import datetime, date, timedelta

print("hello".isalnum())
print("\\".isalnum())
print(" ".isalnum())

print([2, 4, 5][-1])

yesterday = datetime.now() - timedelta(days=1)
print(yesterday)

print(yesterday.strftime("%Y-%m-%d"))


print((date.today() - timedelta(days=1)).strftime("%Y-%m-%d"))
print(datetime.now().strftime("%Y%m%d%H%M%S"))
print(datetime.strptime("2025-07-29 10:24:40", "%Y-%m-%d %H:%M:%S"))

print("capitalize".capitalize())

print("hello".join("123"))