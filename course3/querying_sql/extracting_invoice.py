import sqlite3

# 查看 sqlite db "https://inloop.github.io/sqlite-viewer/"

connection = sqlite3.connect("db/data.db")
c = connection.cursor()

sql = """
select * from invoices where BillingCountry = ? and total >= ?
"""

c.execute(sql, ("Germany", "2.0"))
rows = c.fetchall()

for row in rows:
    print(row)

connection.close()
