Python 3.14.0 (tags/v3.14.0:ebf955d, Oct  7 2025, 10:15:03) [MSC v.1944 64 bit (AMD64)] on win32
Enter "help" below or click "Help" above for more information.
x = 1;
print(x)
1
x += 1;
print(x)
2
exit
Use exit() or Ctrl-D (end-of-file) to exit
exit()
clear
Traceback (most recent call last):
  File "<pyshell#6>", line 1, in <module>
    clear
NameError: name 'clear' is not defined
clear()
Traceback (most recent call last):
  File "<pyshell#7>", line 1, in <module>
    clear()
NameError: name 'clear' is not defined
y = 2;
y +=2;
print(y)
4
print(y);
4
x = input();
4
print(x)
4
if (x%2==0) print("Even");
SyntaxError: invalid syntax
if (x%2 ==0): print("Even")
else: print("Odd");
x = 4;
SyntaxError: invalid syntax
exit();
x = 5;
if (x<10):
    print ("Less than 10");
if (x>=10):
    
SyntaxError: invalid syntax
x = 5;
while (x>0):
    print(x);
    x-=1;

5
4
3
2
1
x = 2
x+=2
print(x)
4
a = 12.5
b = 34.9
c = a * b;
print(c)
436.25
x = 0.6
x = 3.9 * x * (1-x)
print(x)
0.9359999999999999
print"
SyntaxError: unterminated string literal (detected at line 1)
print( "Press 1 for F to C, 2 for C to F" );
Press 1 for F to C, 2 for C to F
choice = input();
if (choice == 1):
  F = input();
  
SyntaxError: unexpected indent
x = 1 + 2 ** 3 / 4 * 5
print(x)
11.0
type("S");
<class 'str'>
type(1.8903)
<class 'float'>
>>> x = int(9.89) + float(9)
>>> print(x)
18.0
>>> y = int(9.86)
>>> print(y)
9
>>> sval = '123';
>>> sval = int(sval) + 1
>>> print(sval)
124
>>> #We can use int() & float() to convert strings to numbers
>>> x = "a"
>>> x = int(x)
Traceback (most recent call last):
  File "<pyshell#55>", line 1, in <module>
    x = int(x)
ValueError: invalid literal for int() with base 10: 'a'
>>> #User Input
>>> name = input('Who R U ?');
Who R U ?
>>> sasanace
Traceback (most recent call last):
  File "<pyshell#58>", line 1, in <module>
    sasanace
NameError: name 'sasanace' is not defined
>>> UserName = input('Who R U?'); print ("Hello" , UserName);
Who R U?sasan
Hello sasan
