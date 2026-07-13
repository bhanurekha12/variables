#oops syntax:
'''class classname():
    name='bhanu'
    age=21
    place='vjw'
    def function_name(methos_name):
        print('Statements')
obj=classname()
print(dir(obj))
obj.function_name()'''

#class declaration:
'''class details():
    name='bhanu'
    age=21
    place='vjw'
    def display(self):
        print(self.name,self.age,self.place)
obj=details()
print(dir(obj))
obj.display()'''

'''class details():
    def data(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display(self):
        print(self.name,self.age,self.place)
obj=details()
print(dir(obj))
obj.data('bhanu',21,'vjw')
obj.display()
obj.data('anas',49,'ntr')
obj.display()'''


#object initialization
'''class details():
    def __init__(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display(self):
        print(self.name,self.age,self.place)
obj=details('bhanu',21,'vjw')
print(dir(obj))
obj.display()'''

#Run-time input
#1
'''class details():
    def __init__(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display(self):
        print(self.name,self.age,self.place)
name=input('Name: ')
age=int(input('Age: '))
place=input('Place: ')
obj=details(name,age,place)
print(dir(obj))
obj.display()'''
#2
'''class details():
    def __init__(self,name,age,place):
        self.name=name
        self.age=age
        self.place=place
    def display(self):
        print(self.name,self.age,self.place)
obj=details(input('Name: '),int(input('Age: ')),input('Place: '))
print(dir(obj))
obj.display()'''

#3
'''class details():
    def __init__(self):
        self.name=input('Name: ')
        self.age=int(input('Age: '))
        self.place=input('Place: ')
    def display(self):
        print(self.name,self.age,self.place)
obj=details()
#print(dir(obj))
obj.display()'''

#Difference btw _ and __
#we generally use it for private varibales, that means whenever we use __ for a variables our python
#interpreter treats it as a special variable in order to avoid name conflicts with methods in inner classes method

class Employee1():
    def __init__(self):
        self.name='Bhanu'
        self._age=21
        self.__salary=100000
obj1=Employee1()
print(dir(obj1))
print(obj1.name)
print(obj1._age)
print(obj1._Employee1__salary)
class Employee2():
    def __init__(self):
        self.name='Anas'
        self._age=49
        self.__salary=200000
obj2 =Employee2()
print(dir(obj2))
print(obj2.name)
print(obj2._age)
print(obj2._Employee2__salary)




























    
