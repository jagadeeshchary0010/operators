Python 3.14.4 (tags/v3.14.4:23116f9, Apr  7 2026, 14:10:54) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
#arthematic
a=4
b=6
print(a+b)
10
print(a-b)
-2
print(a*b)
24
print(a//b)
0
print(a/b)
0.6666666666666666
print(a%b)
4
print(a**b
      0
      
SyntaxError: '(' was never closed
print(a**b)
      
4096

#assignment
      
a=2
      
b=5
      
a+=b
      
a
      
7
a
      
7
a-=1
      
a
      
6
a*=3
      
a
      
18
a//=2
      
a
      
9
a/=5
      
a
      
1.8
a%=4
      
a
      
1.8
b
      
5
b-=2
      
b
      
3
b+=3
      
b
      
6
b*=5
      
b
      
30
b%=5
      
b
      
0
b//=5
      
b
      
0
b//=9
      
b
      
0
b/=6
      
b
      
0.0

#comparision
      
a=3
      
b=9
      
a<b
      
True
a>b
      
False
b>a
      
True
b<a
      
False
a!=b
      
True
a==b
      
False
a<=b
      
True
b>=a
      
True

#logical
      
a=5
      
b=9
      
a<b and b>a
      
True
a<b and b
      
9
a<=b and b>=a
      
True
a!=b and a==b
      
False

a=9
      
b=12
      
a<b or b>a
      
True
a<=b or b>=a
      
True
a!=b or b==a
      
True
a<b or b
      
True

not True
      
False
not False
      
True

#identify
      
a=3
      
type(a) is int
      
True
type(a) id not int
      
SyntaxError: invalid syntax
type (a) is not int
      
False
a=8.9
      
if type(a) is not int
      
SyntaxError: expected ':'
a=5
      
type (a) is not float
      
True
type (a) is float
      
False

#membership
      
a=3,4,5,6,,7,8,9
      
SyntaxError: invalid syntax
9 in a
      
Traceback (most recent call last):
  File "<pyshell#88>", line 1, in <module>
    9 in a
TypeError: argument of type 'int' is not a container or iterable
a=3,4,5,6,7,8,9
      
9 in a
      
True
10 in a
      
False
4 in a
      
True
2 is not a
      
True

#bitwisw
      
a=2
      
b=4
      
a&b
      
0
b&a
      
0
a=4
      
b=3
      
a&b
      
0
b&a
...       
0
>>> bin(1)
...       
'0b1'
>>> bin(2)
...       
'0b10'
>>> bin(3)
...       
'0b11'
>>> 
>>> a=6
...       
>>> b=7
...       
>>> a|b
...       
7
>>> a=4
...       
>>> b=5
...       
>>> a|b
...       
5
>>> 
>>> 
>>> a=8
...       
>>> b=9
...       
>>> a^b
...       
1
>>> a=3
...       
>>> b=7
...       
>>> a^b
...       
4
>>> 
>>> 
>>> a=3
      
b=4
      
~a
      
-4
~b
      
-5

#lift shift
      
a=7
      
a<<2
      
28

#right shift
      
a=9
      
a>>2
      
2

