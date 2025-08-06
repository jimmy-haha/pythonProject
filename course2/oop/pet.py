
class Pet:
    allowed = ['cat', 'dog', 'fish', 'rat']
    
    def __init__(self, name, species):
        
        if species not in Pet.allowed:
            raise ValueError(f"you can't have a {species} pet!")
        self.name = name
        self.species = species
        
    #     python 的toString方法
    def __repr__(self):
        return f"{self.name} and {self.species}"
 

cat = Pet('blue', 'cat')
dog = Pet('Wyatt', 'dog')
print(cat)
print(dog)


class Chicken:
    total_eggs = 0
    
    def __init__(self, species, name, eggs=0):
        self.species = species
        self.name = name
        self.eggs = eggs
    
    def lay_egg(self):
        Chicken.total_eggs += 1
        self.eggs += 1
        return self.eggs
    

