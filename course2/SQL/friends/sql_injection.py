import sqlite3

conn = sqlite3.connect("users.db")
c = conn.cursor()

# 创建表, 创建数据
# c. execute("create table users(name text, password text);")
# users = [("江攀", "abc"), ("blue", "meow")]
# c.executemany("insert into users values (?, ?)", users)

# sql 注入演示
n = input("please input username: \n")
p = input("please input password: \n")
sql = f"select * from users where name = '{n}' and password = '{p}'"

c.execute(sql)

result = c.fetchone()

if result:
    print("WELCOME !!!")
else:
    print("FAILED !!!")
    
    
# 如果密码我不知道, 我输入这样的一串: ' or 1 = 1 -- 同样可以登录进来
# "select * from users where name = '江攀' and password = '' or 1 = 1 --'"

conn.commit()
conn.close()

