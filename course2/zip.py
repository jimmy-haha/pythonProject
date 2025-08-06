# the iterator stops when the shortest input iterable is exhausted
# there are 2 list, take the first one element from each, put them together and then you move down and take the
# second one
num1 = [1, 2, 3, 4]
num2 = [5, 6, 7, 8]
print(list(zip(num1, num2)))

print(dict(zip(num1, num2)))

result = [(1, 5), (2, 6), (3, 7), (4, 8)]
print(list(zip(*result)))  # unpacking result

# 找到每个学生的两次考试的最高分列出来{'dan': 98...}
midterms = [80, 91, 78]
finals = [98, 89, 53]
students = ['dan', 'ang', 'kate']

print([max(t) for t in zip(midterms, finals)])
# 利用dict comprehension方法, 字典推导的方式得出来
# 利用dict comprehension方法, 字典推导的方式得出来
final_grades = {t[0]: max(t[1], t[2]) for t in zip(students, midterms, finals)}
print(final_grades)

# 使用Map的方式推导出来
print(dict(map(lambda t: (t[0], max(t[1], t[2])), zip(students, midterms, finals))))

# map找到最大值, 结果是一个[], 再次与students进行zip
final_grades = dict(zip(students, map(lambda pair: max(pair[0], pair[1]), zip(midterms, finals))))
print(final_grades)


def interleave(str1, str2):
    return ''.join(map(lambda t: ''.join(t), zip(str1, str2)))


print(interleave('hi', 'ha'))  # 'hhia'
print(interleave('aaa', 'zzz'))  # 'azazaz'
print(interleave('lzr', 'iad'))  # 'lizard'
