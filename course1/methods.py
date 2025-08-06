msg = "Hello world"
print(msg.upper())
print(msg.lower())
print("jimmy".capitalize())  # upper case the first letter

# strip => 去除leading and trailing whitespace.
print("  hello    h\t\n".strip())

# "cmowz."不是一个prefix or suffix, 只去除leading和trailing的, 只要leading和trailing中有c 或 m 或 o 或 w 或 z 或 .的都去掉
print('www.example.txt.com'.strip('cmowz.'))


# Replace
races = '3kilometers 5kilometers 10kilometers 41kilometers'
print(races.replace('kilometers', 'km'))
print('$1.99 $2.99 $3.99'.replace('$', ''))   # remove thing
print('$1.99 $2.99 $3.99'.replace('$', '', 2))   # remove thing, 去除前面两个


# find
print("find", '$1.99 $2.99 $3.99'.find('99'))   #7 是index
print("Hello World".count('l'))

# 如何循环一个对象: {}
replacement = {
    '%Y': 'YYYY',
    '%y': 'YY',
    '%m': 'MM',
    '%d': 'DD',
    '%H': 'HH'
}

for search, replace in replacement.items():
    print(search, replace)