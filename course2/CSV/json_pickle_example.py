import json
"""
如果需要把对象序列化成JSON, 反序列成对象, 需要安装jsonpickle
"""


class Cat:
    def __init__(self, name, age):
        self.name = name
        self.age = age


c = Cat("blue", 2)
print(json.dumps(c.__dict__))
