class A:
    def do_something(self):
        print('Method Defined In: A')
        
        
class B(A):
    def do_something(self):
        print('Method Defined In: B')
        
        
class C(A):
    def do_something(self):
        print('Method Defined In: C')
        
        
class D(B, C):
    # def do_something(self):
    #     print('Method Defined In: D')
    pass
        
        
thing = D()
thing.do_something()

# [<class '__main__.D'>, <class '__main__.B'>, <class '__main__.C'>,
# <class '__main__.A'>, <class 'object'>]
print(D.mro())

