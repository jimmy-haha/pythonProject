# _text: signifies that something is supposed to be for internal usage in a class (convention 约定俗成的): 可以c._text

class Comment:
    def __init__(self, username, text, likes):
        self.username = username
        self._text = text
        self.likes = likes
        self.__msg = "I like turtles"
        

c = Comment("davey123", "lol you're so silly", 3)
# _text: signifies that something is supposed to be for internal usage in a class (convention 约定俗成的): 可以用c._text
print(c.username, c._text, c.likes)

# __msg: 会发生name mangling(名称改写), 会发现没有名称是__msg的, 只有_Comment__msg的属性
print(dir(c))
print(c._Comment__msg)



