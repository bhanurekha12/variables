#modules:

#1.A module in python is a single python file it consists python code .
#2.It typically consists of functions,classes and attributes and variables that can be used in other python scripts or programs.
#3.Examples of modules include math.py , random.py or mymodule.py.

#package:
#1.A package in python is a directory containing one or more python modules and an __init__.py file .
#2. The __init__.py file can be empty or contain intialization code for the package.
#3.Examples of packages include numpy , pandas, or dgango.

#library():
#Library can consists of multiple modules and packages, organised to serve a particular purpose or domain.
#examples of libraries such as requests, numpy, pandas, and matplotlib.

#Note:Every python file is a module and import is a keyword and every python file is saved internally with variable name as __main__.
        
#modules:
'''def greetings(name):
    print("Welcome", name)'''

'''a=int(input("enter a value:"))
b=int(input("enter b value:"))
print("the sum is",a+b)'''

'''details={"idnos":[20,40,60],
         "names":["bhanu","deeksha","tanmai"],
         "marks":[70,80,90]}'''

'''def dummy():
    if __name__=="__main__":
        print("this program is run as script")
    else:
        print("this program is run as module")
dummy()'''

# 1 :math module

'''import math
print(math.pi)
print(math.pi*3)
print(math.sqrt(2))
print(math.pow(2,2))
print(math.log(10))
print(math.sin(30))
print(math.cos(60))
print(math.tan(45))
print(math.ceil(6.9))
print(math.ceil(0.4))
print(math.floor(4.9))
print(math.factorial(120))'''

#
'''from math import pi,sqrt,log
print(pi)
print(sqrt(3))
print(log(20))'''


# 2 :sys module:
'''import sys
print(sys.path)


for i in sys.path:
    print(i)'''


# 3 :os module:
'''import os
print(os.path)
#print(os.getcwd())  #current location path
#print(os.listdir())                #all the files saved on desktop would be displayed
#print(os.mkdir("june24"))
print(os.chdir("C:\\Users\\bhanu\\Downloads"))  # to display files in downloads 
print(os.listdir())'''


# 4: random module:
#To generate random number in python, randint funtion is used .this function is defined in random module.
#python defines a set of functions that are used to generate or manipulate random numbers throught the random module.

#(1):random module():
'''import random
a=random.sample(range(10,40),5)
print(a)'''

#(2):randint():
'''import random
a=random.randint(20,50)
print(a)'''

#(3): choice():
'''import random
a=[10,40,80,30,22]
b=random.choice(a)
print(b)'''


#task:
'''import random
while True:
    a=int(input("enter roll of dice:"))
    b=random.randit(1,6)
    print(b)
    m=int(input("choose an option: 1 yes
                                    2 no"))
    print("stop")
    if m==1:
          continue
    else:
        break'''

# 5 calendar module
'''import calendar
year=2026
month=6
print(calendar.month(year,month))'''

'''import calendar
year=2026
print(calendar.calendar(year))'''

'''import calendar
year=int(input("enter year"))
month=int(input("month"))
print(calendar.month(year,month))'''

#date & time
'''from datetime import date
a=date.today()
print(a)'''

'''import datetime
a=datetime.datetime.now()
print(a)'''

'''import time
a=time.time()
print(a)            #epoich time

b=time.localtime(a)
print(b)

print(f"today date is {b.tm_mday}-{b.tm_mon}-{b.tm_year}")      #today date is 25-6-2026

print(f"current time is {b.tm_hour}:{b.tm_min}:{b.tm_sec}")     #current time is 9:56:59  

print(f"day is {b.tm_yday}-{b.tm_mday}-{b.tm_isdst}")           #day is 176-25-0'''

#task
'''import time
import random
for i in range(10):
    a=random.randint(1,10)
    print(a)
    time.sleep(2)'''

# 6 error handling:

#(1)syntax error-compile error
'''for i in range(10)
print(i)'''
#(2)run_time error-during execution time
'''a=int(input("enter a value"))
b=int(input("enter b value"))
print(a//b)'''                 # by giving float as value 

#(3)logical_error-error in logic(can't be visible)
'''a=10
if a<5:
    print("true")'''


#exception handling:
#1)->try: Instructions from which we are expecting the exceptions.
#2)->except: Exception is raised in try block.It will be handle by this block.
#3)->else: Optional(no exceptions)
#4)->finally:(Always)

'''while True:
    try:
        a=int(input("a value"))
        b=int(input("b value"))
        c=a//b
        print(c)
    except:
        print(" exception is raised")
    else:
        print("no  exceptions")
    finally:
        print("program ends")'''

#regex(regular expressions):
#definition: Regular expressions are powerful tools(module) embedded in python which is mainly used to find a pattern within a
#given string or statements or files and we mainly use it for text manipulation.

'''a="bhanu is in vjwda"
print(a)'''

'''a="bhanu\nis\tin\nvjwda"
print(a)'''

#rstring
'''a=r"bhanu\nis\tin\nvijwda"
print(a)'''                         #o/p:bhanu\nis\tin\nvijwda

#regex methods:compile(),search(),findall(),split(),sub()        

#sequence characters:
'''\w->it matches alphanumeric
\w->it matches non-alphanumeric
\d->it matches any digit
\D->it matches non-digit
\s->it represents white spaces
\S->it represents non-white spaces'''

#compile()
'''import re
a="code map maths cash money cup monkey cap mug"
b=re.compile(r"m\w\w\w\w")
print(b)                           #o/p:re.compile('m\\w\\w\\w\\w')

#serch()
c=b.search(a)
print(c) '''                       #o/p:<re.Match object; span=(9, 14), match='maths'>


'''c=re.search(r"m\w+",a)
print(c) '''                           #o/p:<re.Match object; span=(5, 8), match='map'>

#findall()
'''d=re.findall(r"m\w+",a)
print(d) '''                                   #o/p:['map', 'maths', 'money', 'monkey', 'mug']

'''d=re.findall(r"c\w+",a)
print(d) '''                                   #o/p:['code', 'cash', 'cup', 'cap']

#split():

'''b=re.split(r"m",a)
print(b)                        #o/p:['code ', 'ap ', 'aths cash ', 'oney cup ', 'onkey cap ', 'ug']

c=re.split(r"\S",a)
print(c)  '''                  #o/p:['', '', '', '', ' ', '', '', ' ', '', '', '', '', ' ', '', '', '', ' ', '', '', '', '', ' ', '', '', ' ', '', '', '', '', '', ' ', '', '', ' ', '', '', '']

#sub():

'''import re
a="bhanu chittibomma"
b=re.sub("bhanu","buddi",a)             #o/p:buddi chittibomma
print(b)'''

'''a="year 2026 26 date 6 month"
b=re.findall(r"\d+",a)
print(b)                        #o/p:['2026', '26', '6']


a="year 2026 26 date 6 month"
b=re.findall(r"\D+",a)
print(b)'''                        #o/p:['year ', ' ', ' date ', ' month']

#file handling:
#write()
'''a=open("bhanu.txt","w")
a.write("codegnan")
a.close()'''

'''a=open("bhanu.txt","w")
a.write("python")
a.close()'''

#append()
'''a=open("bhanu.txt","a")
a.write("\theyy")
a.close()'''

#runtime:
'''a=open("bhanu.txt","w")
a.write(input("Value:"))
a.close()'''

'''a=open("bhanu.txt","w")
b=input("Data\n")
a.write(b)
a.close()'''
#readlines()
'''a=open("bhanu.txt")
#print(a.read())             #will display entire content
#print(a.readline())         #will display first line
#print(a.readlines())           #will display with\n
print(a.read(6))'''                #only 6 characters will be displayed
    
#writelines()->it makes every object side by side
'''a=open("bhanu.txt","w")
b=["bhanu","deeksha","tanmai","rekha"]
a.writelines(b)
a.close()'''                            #bhanudeekshatanmairekha


'''a=open("bhanu.txt","w")
b=["bhanu","deeksha","tanmai","rekha"]
a.writelines("\n".join(b))
a.close()'''

'''a=open("Functions.py")
print(a.read())'''

'''a=open("C:\\Users\\bhanu\\Desktop\\pfs-035\\mymodules.py")
print(a.read())'''

'''import os
print(os.path)
print(os.getcwd())
print(os.chdir(r"C:\Users\bhanu\Downloads"))
print(os.listdir())
b=open("NetMirror")
print(b.read())'''




















 
