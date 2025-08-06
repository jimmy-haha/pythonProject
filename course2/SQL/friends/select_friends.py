import sqlite3

conn = sqlite3.connect("my_friends.db")
c = conn.cursor()
c.execute("select * from friends")

# 使用iterator over cursor, 这里不是一个list
for result in c:
    print(result)

# fetch on result
# print(c.fetchone())

# fetch all results as list
# print(c.fetchall())

conn.commit()
conn.close()