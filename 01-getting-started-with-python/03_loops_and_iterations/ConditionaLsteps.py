#This script simulates compare function
inputNum = input("Enter X as a random integer: ");
comparedNum = input("With which numer do you want to compare? call it Y");
inputNum = int(inputNum); #converting string to integer
comparedNum = int(comparedNum);
if (inputNum > comparedNum):
    print("X > Y");
if (inputNum == comparedNum):
    print ("X == Y");
if (inputNum < comparedNum):
    print("X < Y");