#single inheritance:
'''class father():
    def weight(self):
        print("Weight=85")
class child(father):
    def height(self):
        print("height=195")
a=child()
a.height()
a.weight()'''

#multiple inheritance:
'''class father():
    def eyes(self):
        print("eyes=brown")
class mother():
    def hair(self):
        print("hair=golden brown")
class child(father,mother):
    def features(self):
        print("brown,golden brown")
a=child()
a.features()
a.hair()
a.eyes()'''

#multi-level inheritance:
'''class grandparent():
    def height(self):
        print("height=198")
class parent():
    def color(self):
        print("color=fair")
class child(grandparent,parent):
    def features(self):
        print("198,fair")
a=child()
a.features()
a.color()
a.height()'''
#multi-level:
'''class grandparent():
    def land(self):
        print("3 acres")
class parent(grandparent):
    def house(self):
        print("100 sqft")
class child(parent):
    def car(self):
        print("BMW")
a=child()
a.land()
a.house()
a.car()'''

#hierarical inheritance:Is where one parent class in inherited by multiple child classes.
'''class Employee():  #parent-1
    def company(self):
        print("Codegnan it solutions")
class Trainer(Employee):#child-1
    def teaching(self):
        print("trainer teach the code")
class Developer(Employee):#child-2
    def develop(self):
        print("developer develops the code")
a=Trainer()
a.teaching()
a.company()
b=Developer()
b.develop()'''

#hybrid inheritance:It means combining more than one type of inheritance.For example (hierarical  inheritance+ multiple inheritance)
'''class person():
    def details(self):
        print("Details")
class student(person):
    def studying(self):
        print("Student is studying")
class teacher(person):
    def teaching(self):
        print("Teacher is teaching")
class teaching_assistant(student,teacher):
    def doubts(self):
        print("clarifying doubts")

a=teaching_assistant()
a.details()
a.studying()
a.teaching()
a.doubts()'''

#super()
'''class parent():#super class
    def __init__(self,name):
        self.name=name
        print("parent constructor")
class child(parent):#sub class
    def __init__(self,name,age):
        super().__init__(name)   
        self.name=name
        self.age=age
        print("child constructor")
a=child("bhanu",21)
print(a.name)
print(a.age)'''

  
  


























