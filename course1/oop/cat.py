
class Cat:
    def __init__(self, name):
        self.name = name
        
    def meow(self):
        print(f'{self.name} meows!!!')
        

class Lion(Cat):
    def __init__(self, name, pride_name):
        super().__init__(name)
        self.pride_name = pride_name
        
    def roar(self):
        print(f'{self.name} roars!!!')
        

lion = Lion('king', 'xyz')
lion.roar()
lion.meow()


# 运行时多态是否必须涉及重写?
#  => 是的，必须有重写才能体现“子类行为替代父类行为”, 要有可能不重写(实例方法), 如果不重写还是调用父类的方法(通过继承得到的)
# 是否必须写 `@Override` 注解？
# =>不强制，但**强烈推荐**写，有助于避免拼写错误和语法错误

