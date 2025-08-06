# 重写__add__方法, 使得 Object + Object = 得到一个值
# 重写__repr__: print(Object)
# 重写__mul__:
# 重写__len__:

# 创建一个Grumpy dictionary
class GrumpyDict(dict):
    
    def __repr__(self):
        print("NONE OF YOUR BUSINESS")
        return super().__repr__()
    
    def __missing__(self, key):
        print(f"you want {key}? well it ain't here")
    
    def __setitem__(self, key, value):
        print("YOU WANT TO CHANGE THE DICTIONARY?")
        print("OK FINE...")
        super(GrumpyDict, self).__setitem__(key, value)


data = GrumpyDict({"first": "Tom", "animal": "cat"})
print(data)

print(data['city'])
data['city'] = 'Tokyo'
print(data)


class Train:
    
    def __init__(self, num_cars):
        self.num_cars = num_cars
    
    def __repr__(self):
        return f"{self.num_cars} car train"
    
    def __len__(self):
        return self.num_cars


a_train = Train(4)
print(a_train)  # 4 car train
len(a_train)  # 4