"""有了 w mode, 文件可以自动创建出来"""
with open("files/write.txt", "w") as file:
    file.write("您好\n")
    file.write("我是江, 很高兴见到你\n")
    file.write("谢谢你的招待, 下次见\n")

"""
    mode:
    r(reading, working with an EXISTING file),
    w(writing),
    a(append)
"""
"""例子: 读取一个文件内容, 然后reverse内容, write到另外一个文件中去"""


def copy_and_reverse(from_file, to_file):
    with open(from_file) as ff:
        with open(to_file, 'w') as tf:
            tf.write(ff.read()[::-1])
            

copy_and_reverse("files/from_file.txt", "files/to_file.txt")


"""统计 statistics """
"""统计文件内容, 有多少行, 多少个words, 多少个characters, 返回一个dict"""


def statistics(file_name):
    with open(file_name) as fn:
        lines = fn.readlines()
        return {
            "lines": len(lines),
            "words": sum(len(line.split()) for line in lines),
            "characters": sum(len(line) for line in lines)
        }


"""
Python作用域规则总结：
✅ 不创建新作用域的语句：

if/elif/else
for/while 循环
with 语句
try/except/finally

❌ 创建新作用域的：

函数定义 (def)
类定义 (class)
列表/字典推导式（有限作用域）
"""
