class Animal:
    def __init__(self, name):
        self.name = name
    
    def make_sound(self):
        print(f"{self.name} makes a generic animal sound")
        return "generic sound"
    
    def introduce(self):
        print(f"I am {self.name}, an animal")


class Cat(Animal):
    def __init__(self, name, breed):
        super().__init__(name)  # 调用父类构造方法
        self.breed = breed
    
    def make_sound(self):  # 重写父类方法
        print(f"{self.name} meows softly")
        return "meow"
    
    def introduce(self):  # 重写父类方法
        # 方法1: 使用super()调用父类方法
        super().introduce()  # 先调用父类的introduce
        print(f"I am also a {self.breed} cat")


class Lion(Cat):
    def __init__(self, name, breed, pride_name):
        super().__init__(name, breed)
        self.pride_name = pride_name
    
    def make_sound(self):  # 再次重写
        print(f"{self.name} roars loudly!")
        return "roar"
    
    def introduce(self):  # 再次重写
        super().introduce()  # 调用Cat的introduce（会连锁调用Animal的）
        print(f"I am the king of {self.pride_name} pride")
    
    def all_sounds(self):
        """演示如何调用不同层级的同名方法"""
        print("\n=== 调用不同层级的make_sound方法 ===")
        
        # 调用当前类(Lion)的方法
        print("1. Lion的make_sound:")
        self.make_sound()
        
        # 调用父类(Cat)的方法
        print("\n2. Cat的make_sound:")
        super().make_sound()
        
        # 调用指定类的方法 - 方法1: 使用类名直接调用
        print("\n3. Animal的make_sound (方法1 - 类名调用):")
        Animal.make_sound(self)
        
        # 调用指定类的方法 - 方法2: 使用super()的高级用法
        print("\n4. Animal的make_sound (方法2 - super高级用法):")
        super(Cat, self).make_sound() # 调用的是cat父类animal的方法


# 创建实例并测试
print("=== 创建Lion实例 ===")
simba = Lion("Simba", "African Lion", "Pride Rock")

print("\n=== 基本方法调用 ===")
simba.make_sound()  # 调用Lion重写的方法

print("\n=== 介绍方法（展示继承链调用）===")
simba.introduce()

print("\n=== 展示所有层级的make_sound方法 ===")
simba.all_sounds()

print("\n" + "=" * 50)
print("=== 直接通过类调用方法 ===")

# 也可以直接通过类名调用特定类的方法
print("直接调用Animal.make_sound:")
Animal.make_sound(simba)

print("\n直接调用Cat.make_sound:")
Cat.make_sound(simba)

print("\n直接调用Lion.make_sound:")
Lion.make_sound(simba)

print("\n" + "=" * 50)
print("=== 方法解析顺序(MRO) ===")
print("Lion的MRO:", Lion.__mro__)
print("这决定了方法查找的顺序")

# 动态方法调用示例
print("\n=== 动态获取和调用方法 ===")
# 获取当前对象实际调用的方法
bound_method = simba.make_sound
print(f"绑定方法: {bound_method}")
bound_method()

# 获取类中的原始方法
unbound_method = Lion.make_sound
print(f"未绑定方法: {unbound_method}")
unbound_method(simba)

print("\n=== 自己测试 ===")
print("用Cat.make_sound(simba)调用cat的make sound方法", Cat.make_sound(simba))
print("用super(Lion, simba)调用cat的make sound方法", super(Lion, simba).make_sound)