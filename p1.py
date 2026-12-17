Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
print("hello python")
hello python
print("rutuja")
rutuja
print("msbte")
msbte
x=9
y=5
print("x+y")
x+y
x=6
y=3
print(x=u)
Traceback (most recent call last):
  File "<pyshell#8>", line 1, in <module>
    print(x=u)
NameError: name 'u' is not defined
x=6
y=3
print(x+y)
9
x=4
y=2
print(x-y)
2
x=8
y=3
print(x*y)
24
x=7
y=4
print(x/y)
1.75
x=8
y=1
print(x**y)
8
x=3
y=8
print(x%y)
3
x=7
y=5
print(x//y)
1
x=5
y=5
print(x is z)
Traceback (most recent call last):
  File "<pyshell#32>", line 1, in <module>
    print(x is z)
NameError: name 'z' is not defined
print(x>y)
False
x=6
y=3
print(x<y)
False
r=5
h=3
r=3
h=8
area=2 3.14r(r+h)
SyntaxError: invalid decimal literal
area=2*3.14r(r+h)
SyntaxError: invalid decimal literal
area=2*3.14*r(r+h)
Traceback (most recent call last):
  File "<pyshell#43>", line 1, in <module>
    area=2*3.14*r(r+h)
TypeError: 'int' object is not callable
area=2*3.14*r(r+h);
Traceback (most recent call last):
  File "<pyshell#44>", line 1, in <module>
    area=2*3.14*r(r+h);
TypeError: 'int' object is not callable
r=3
h=8
pi=3.14
area=2 *pi *r(r+h)
Traceback (most recent call last):
  File "<pyshell#48>", line 1, in <module>
    area=2 *pi *r(r+h)
TypeError: 'int' object is not callable
>>> import math
... 
... 
... def calculate_cylinder():
...     # Get user input for radius and height
...     radius = float(input("Enter the radius of the cylinder: "))
...     height = float(input("Enter the height of the cylinder: "))
... 
...     # Calculate surface area and volume
...     surface_area = 2 * math.pi * radius * (radius + height)
...     volume = math.pi * (radius**2) * height
... 
...     # Display the results rounded to 2 decimal places
...     print(f"Total Surface Area: {surface_area:.2f}")
...     print(f"Volume: {volume:.2f}")
... 
... 
... calculate_cylinder()
... 
SyntaxError: multiple statements found while compiling a single statement
>>> r=float(input)"Enter radius:"))
SyntaxError: unmatched ')'
>>> SyntaxError: unmatched ')'
SyntaxError: invalid syntax
>>> r=float(input("Enter radius:"))
Enter radius:5
>>> h=float(input("Enter heighjt:"))
Enter heighjt:10
>>> pi=3.14
>>> tsa=2*pi*r*(r+h)
>>> volume=pi*r*r*h
>>> print("Total Surfaced Area=",tsa)
Total Surfaced Area= 471.00000000000006
>>> print("Volume="volume)
SyntaxError: invalid syntax. Perhaps you forgot a comma?
>>> print("volume=",volume)
volume= 785.0
>>> a= int(input("Enter first number:"))
Enter first number:10
>>> b=int(input("Enter second number:))
...             
SyntaxError: unterminated string literal (detected at line 1)
>>> b=int(input("Enter second number:"))
...             
Enter second number:5
