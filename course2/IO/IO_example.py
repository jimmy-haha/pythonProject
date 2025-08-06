file = open("files/story.txt")
print(file.read())

"""IO流未关闭, 追加一行story.txt 继续读取"""
print(file.read())

"""重置cursor, 从头开始读取. 这个0是字符串的index"""
file.seek(0)
print(file.read())

"""可以用readline, 一行行读取"""
file.seek(0)
print(file.readline())
print(file.readline())

"""可以用readlines(), 读取成一个list"""
file.seek(0)
print(file.readlines())

file.close()


"""最常用的方式, 用With as的syntax, 可以自动关闭file"""
"""最常用的方式, 用With as的syntax, 可以自动关闭file"""
"""最常用的方式, 用With as的syntax, 可以自动关闭file"""
with open("files/story.txt") as f:
    content = f.read()

"""文件已经关闭了, 但是content已经保存下来了"""
print(f.closed)
print(content)






