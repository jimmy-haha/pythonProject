import sqlite3

conn = sqlite3.connect("my_friends.db")
c = conn.cursor()
# c.execute("create table friends (first_name text, last_name text, closeness integer);")

# insert_query = '''
# insert into friends values ('jiang', 'pan', 9)
# '''
# c.execute(insert_query)

# # BAD! DO NOT DO THIS
# from_form = "Dana"
# query = f"insert into friends (first_name) values ('{from_form}');"

# BETTER WAY !
# form_first = "Mary-Todd"
# query = "insert into friends (first_name) values (?)"

data = ("江", "攀", 10)
query = "insert into friends values (?, ?, ?)"
c.execute(query, data)

conn.commit()
conn.close()