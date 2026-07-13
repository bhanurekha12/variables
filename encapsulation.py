#Encapsulation: Combines multiple units into single unit is known it as encapsulation.
#3 types:  1 public data
          #2 protected data
          #3 private data

#public data:
'''class parent():
    publicdata=100
    def method1(self):
        print(self.publicdata)
class child(parent):
    def method2(self):
        print(self.publicdata)
obj1=child()
obj1.method1()
obj1.method2()'''

#_protecteddata():
'''class parent():
    _protecteddata=10
    def method1(self):
        print(self._protecteddata)
class child(parent):
    def method2(self):
        print(self._protecteddata)
obj1=child()
obj1.method1()
obj1.method2()
print(obj1._protecteddata)'''

#__privatedata
'''class parent():
    __privatedata="bhanu"
    def method1(self):
        print(self.__privatedata)
class child(parent):
    def method2(self):
        print(self._parent__privatedata)
obj1=child()
obj1.method1()
obj1.method2()'''

#Abstraction:Hiding unnecessary information from user is caled abstraction.
#Abstract class:If a class contain one or more than abstract method then the class is called abstract class.
#Abstract method:If the method is declared without implementation is called abstract method.  

'''class parent():
    def method1(self):
        pass
a=parent()
a.method1()'''

'''class parent():
    def method1(self):
        print("data")
a=parent()
a.method1()'''

'''from abc import ABC, abstractmethod
class A():
    def method1(self):
        print("python course")
obj=A()
obj.method1()'''

'''from abc import ABC, abstractmethod
class A(ABC):
    def method1(self):
        print("python course")
obj=A()
obj.method1()'''

'''from abc import ABC,abstractmethod
class A(ABC):
    @abstractmethod
    def method1(self):
        print("python course")
obj=A()
obj.method1() ''' #error

'''from abc import ABC, abstractmethod
class A(ABC):
    @abstractmethod
    def method1(self):
        pass
    def method2(self):
        print("method2 is implemented")
    @abstractmethod
    def method3(self):
        pass
class B(A):
    def method1(self):
        print("method1 is implemented")
    def method3(self):
        print("method3 is implemented")
obj1=B()
obj1.method1()
obj1.method2()
obj1.method3()'''

#contact base management system:
        
























    
