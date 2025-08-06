from example import Employee


class Dog:
    def __init__(self, name, breed, location):
        self.name = name
        self.breed = breed
        self.location = location
        self.tricks = []
        
    def add_trick(self, trick):
        self.tricks.append(trick)
        
    def bark(self):
        print(f'{self.name} says WOOF!')
    
    def say(name):
        print('hello' + name)
        
        
elton = Dog('Elton', 'Husky', 94932)
print(elton)
print(type(elton))
print(isinstance(elton, Dog))
print(elton.name, elton.breed, elton.tricks, elton.location)
elton.add_trick('sit')
print(elton.name, elton.breed, elton.tricks, elton.location)
elton.bark()


emp = Employee('康', 50000)
print(emp.get_info())


