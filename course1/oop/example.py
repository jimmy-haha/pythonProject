class Example:
    
    def __init__(self, name):
        self.name = name
        self.count = 0
    
    @classmethod
    def class_method(cls):
        return '实例方法'
    
    def instance_method(self):
        return self.name
    
    
example = Example('江')
print("class method 用实例调用方式: ", example.class_method())
print("class method 调用方式: ", Example.class_method())
print("instance method 调用方式: ", example.instance_method())
    
# 实例方法：需要 self，用于访问实例的属性和方法
# 类方法：需要 cls（用 @classmethod 装饰）
# 静态方法：不需要任何特殊参数（用 @staticmethod 装饰）
# 普通函数：不需要 self 这几种方法有什么特点? 使用场景如何, 这些注解必须要加上吗?


class Employee:
    print("类型定义中的print会执行")
    company = 'Tech Corp'
    employee_count = 0
    
    def __init__(self, name, salary):
        self.name = name
        self.salary = salary
        self.type = 'human'  # type这个不用传进来, 是固定的
        Employee.employee_count += 1
        
#     实例方法操作员工数据
    def get_info(self):
        return f'{self.name}: ${self.salary}'

    def give_raise(self, amount):
        self.salary += amount
        return f'{self.name} 加薪 ${amount}, 新工资: ${self.salary}'
    
    @classmethod
    def get_company_info(cls):
        return f'公司: {cls.company}, 员工总数: {cls.employee_count}'
    
    @classmethod
    def create_intern(cls, name):
        return cls(name, 30000)
    
    @classmethod
    def from_string(cls, name_salary):
        name, salary = name_salary.split(',')
        return cls(name, int(salary))
    
#     静态方法 - 工具函数, 不依赖类或者实例数据
    @staticmethod
    def calculate_annual_tax(salary):
        if salary < 50000:
            return salary * 0.15
        else:
            return salary * 0.25
        
    @staticmethod
    def format_salary(salary):
        return f'${salary}'
    
    @staticmethod
    def is_senior_level(salary):
        return salary >= 80000
    

# 普通方法, 完全独立
def calculate_company_overhead(employee_count):
    return employee_count * 5000


def format_employee_report(employees):
    return '\n'.join([emp.get_info() for emp in employees])
    

if __name__ == '__main__':
    emp1 = Employee('Alice', 75000)
    emp2 = Employee('Bob', 60000)
    print("=== 实例方法 ===")
    print("=== 实例方法 ===")
    print(emp1.get_info())
    print(emp1.give_raise(5000))
    
    print("=== 类方法 ===")
    print("=== 类方法 ===")
    print(Employee.get_company_info())
    intern = Employee.create_intern('小李')
    employee_elton = Employee.from_string('Elton, 40000')
    print("=== 静态方法 ===")
    print("=== 静态方法 ===")
    print("计算40000的年度税费", Employee.calculate_annual_tax(40000))
    print("计算Elton是不是Senior员工", Employee.is_senior_level(employee_elton.salary))
    print(Employee.format_salary(employee_elton.salary))

    print("=======普通函数=======")
    print(format_employee_report([emp1, emp2, intern, employee_elton]))
    
    
# 导入时不执行的
# 1. if __name__ == '__main__': 块中的代码
# 2. 函数体内的代码（直到函数被调用）
# 3. 方法体内的代码（直到方法被调用）

# 导入时会执行的代码
# 1.变量赋值和计算
#     x = 10
#     y = 5 + 3
#
# 2. 函数和类的定义(但是不执行函数体)
#     def fun():
#         print("函数体")
#
# 3. 类定义体中的代码
# class MyClass:
#     print("会执行")
#     x = 10 # 会执行
#
# 4. 直接的函数调用
# result = some_function() # 会执行
#
# 5. 对象创建
#     obj = MyClass()  # 会执行
#
# 6. 控制流语句
#     for i in range(3):
#         print(i)
#
#     if condition:
#         print("执行")
#
# 7. 装饰器
# @decorator
# def func():
#     pass
#
# 8. 导入其他模块
# import os
#
# 9. 全局变量修改
# global_var = "modified"
