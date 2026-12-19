# this script simulates MAX with return keywords

def addTwoNum (a, b):
    c = float(a) + float(b);
    return c; #FruitFull functions return value


print('Hi I am basic stat simulator');
n = input(' How many numbers do you enter?');
try:
    n = int(n);
except:
    n = -1

if (n == -1):
    n = input('Error! Enter in numeric format.');
    n = int(n);

