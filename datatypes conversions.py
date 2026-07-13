Python 3.14.3 (tags/v3.14.3:323c59a, Feb  3 2026, 16:04:56) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#int
int(5)
5
int(3.5)
3
int("bhanu")
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    int("bhanu")
ValueError: invalid literal for int() with base 10: 'bhanu'
int(3j+1)
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    int(3j+1)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
int(True)
1
int(False)
0
#float
float(2)
2.0
float(8.9)
8.9
float("bhanu")
Traceback (most recent call last):
  File "<pyshell#11>", line 1, in <module>
    float("bhanu")
ValueError: could not convert string to float: 'bhanu'
float(5j+2)
Traceback (most recent call last):
  File "<pyshell#12>", line 1, in <module>
    float(5j+2)
TypeError: float() argument must be a string or a real number, not 'complex'
float(True)
1.0
float(False)
0.0
#str
str(3)
'3'
str(2.3)
'2.3'
str("Bhanu")
'Bhanu'
str(7+3j)
'(7+3j)'
str(True)
'True'
str(False)
'False'
#complex
>>> complex(5)
(5+0j)
>>> complex(2.3)
(2.3+0j)
>>> complex("Bhanu")
Traceback (most recent call last):
  File "<pyshell#25>", line 1, in <module>
    complex("Bhanu")
ValueError: complex() arg is a malformed string
>>> complex("2j+4)
...         
SyntaxError: unterminated string literal (detected at line 1)
>>> complex(2j+4)
...         
(4+2j)
>>> complex(True)
...         
(1+0j)
>>> complex(False)
...         
0j
>>> #bool
...         
>>> bool(9)
...         
True
>>> bool(3.6)
...         
True
>>> bool("Bhanu")
...         
True
>>> bool(5j+1)
...         
True
>>> bool(True)
...         
True
>>> bool(False)
...         
False
