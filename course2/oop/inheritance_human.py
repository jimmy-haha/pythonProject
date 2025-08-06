class Human:
    
    def __init__(self, name, age):
        self.name = name
        if age < 0:
            self._age = 0
        else:
            self._age = age
    
    @property
    def age(self):
        return self._age
    
    @age.setter
    def age(self, value):
        if value < 0:
            self._age = 0
        else:
            self._age = value
        

human = Human('江', -12)
print(human.name, human.age)

# 调用set方法
human.age = 12
# 调用get方法
print(human.age)


class Character:
    
    def __init__(self, name, hp, level):
        self.name = name
        self.hp = hp
        self.level = level
    
    
class NPC(Character):
    
    def __init__(self, name, hp, level):
        super(NPC, self).__init__(name, hp, level)
        
    def speak(self):
        print("I heard there were monsters running around last night!")


villager = NPC("Bob", 100, 12)
villager.name  # Bob
villager.hp  # 100
villager.level  # 12
villager.speak()