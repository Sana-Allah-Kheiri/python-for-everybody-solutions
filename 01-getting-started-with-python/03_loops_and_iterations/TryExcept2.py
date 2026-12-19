#This example is based on the second example of Chapter 3 Part 2
RawString = input("Enter a number");
try:
    RawString = int (RawString);
except:
    RawString = -1;
if (RawString == -1):
    print("Your input was not a number, try again");
else:
    print ('Nice Job! You entered a number :P');