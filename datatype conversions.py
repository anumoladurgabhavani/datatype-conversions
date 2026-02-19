Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#datatype coversions
#int()
int(7)
7
int(7.8)
7
int("durga")
Traceback (most recent call last):
  File "<pyshell#4>", line 1, in <module>
    int("durga")
ValueError: invalid literal for int() with base 10: 'durga'
int(7+9j)
Traceback (most recent call last):
  File "<pyshell#5>", line 1, in <module>
    int(7+9j)
TypeError: int() argument must be a string, a bytes-like object or a real number, not 'complex'
int(True)
1
int(False)
0
#float
float(3)
3.0
float(7.8)
7.8
float("hi")
Traceback (most recent call last):
  File "<pyshell#11>", line 1, in <module>
    float("hi")
ValueError: could not convert string to float: 'hi'
float(6)
6.0
=
float(6+9j)
Traceback (most recent call last):
  File "<pyshell#13>", line 1, in <module>
    float(6+9j)
TypeError: float() argument must be a string or a real number, not 'complex'
float(True)
1.0
float(False)
0.0
#string
str(7)
'7'
str(8.9)
'8.9'
str("hello")
'hello'
>>> str(6+9j)
'(6+9j)'
>>> str(True)
'True'
>>> str(False)
'False'
>>> #complex
>>> complex(2)
(2+0j)
>>> complex(6.7)
(6.7+0j)
>>> complex("python")
Traceback (most recent call last):
  File "<pyshell#26>", line 1, in <module>
    complex("python")
ValueError: complex() arg is a malformed string
>>> complex(4+9j)
(4+9j)
>>> complex(True)
(1+0j)
>>> complex(False)
0j
>>> #bool
>>> bool(7)
True
>>> bool(5.6)
True
>>> bool("hi")
True
>>> bool(6+8j)
True
>>> nool(True)
Traceback (most recent call last):
  File "<pyshell#35>", line 1, in <module>
    nool(True)
NameError: name 'nool' is not defined. Did you mean: 'bool'?
>>> bool(True)
True
>>> bool(False)
False
