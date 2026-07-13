#operator overloading
'''a=3;b=5
print(a+b)#normal
print(a.__add__(b))
print(a.__add__(8))
print((5).__add__(b))
print(a.__sub__(b))
print(a.__mul__(b))
#print(a.__div__(b))#error
print(a.__pow__(b))
print(a.__eq__(4))
print(a.__ge__(b))
print(b.__le__(a))
a=[1,2,3,4,5,6];b=[7,8,9,0]
print(a.__add__(b))
print(a.__getitem__(2))
print(b.__getitem__(1))
a="bhanu";b="rekha"
print(a.__add__(b))
print('code'.__add__('gnan'))
a='bhanu';b='rekha'
print(a.__add__(''+b).title())'''

#overridding
'''class A():
    def __init__(self,a):
        self.a=a
    def __add__(self,value):
        return self.a*value.b
class B():
    def __init__(self,b):
        self.b=b
x=A(2)
y=B(3)
print(x+y)'''

#method overloading
'''class New():
    def sum(self,a=None,b=None,c=None):
        if a!=None and b!=None and c!=None:
            print('Sum:',a+b+c)
        elif a!=None and b!=None:
            print('Product:',a*b)
        else:
            print('program ends...')
o=New()
o.sum(5,3,2)
o.sum(2,5)
o.sum(a=4,b=2)'''

'''class New():
    def sum(self,a=4,b=2,c=8):
        if a!=4 and b!=6 and c!=8:
            print('Sum:',a+b+c)
        elif a!=7 and b!=3:
            print('Product:',a*b)
        else:
            print('Program ends..')
o=New()
o.sum()
o.sum(5,3,2)
o.sum(2,6)
o.sum(a=9,b=2)'''

'''class New():
    def sum(self,a=3,b=8,c=5):
        if a!=3 and b!=6 and c!=5:
            print('Sum:',a*b)
        elif a==7 and b!=9:
            print('Product:',a*b)
        else:
            print('Program ends...')
o=New()
o.sum()
o.sum(5,3,2)
o.sum(a=7,b=7)'''

#method overridding
'''class Animal():
    def speak(self):
        print('Sound')
class Dog():
    def speak(self):
        print('Bark')
a=Animal()
b=Dog()
a.speak()
b.speak()'''

'''class v1():
    def ve(self):
        print("V1")
class v2():
    def ve(self):
        print("V2")
a=v1()
b=v2()
a.ve()
b.ve()'''

































