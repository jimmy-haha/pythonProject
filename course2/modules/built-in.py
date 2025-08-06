import keyword

def contains_keyword(*args):
    return any(keyword.iskeyword(arg) for arg in args)


print(contains_keyword("four", "for", "if"))
print(contains_keyword("def", "haha", "lol", "chicken", "alaska"))