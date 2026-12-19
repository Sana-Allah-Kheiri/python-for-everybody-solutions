# We put ONLY line or lines of code in TRY block
# If that line goes wrong, the interpreter skips to except block
# Good Practice: Always Minimize lines in try block

#example 1
aStr = input("Enter an string");

try:
    aStr = int(aStr);
except:
    aStr = -1;


if(aStr == -1):
    print("String had alphabets");
if (aStr != -1):
    print("String was numerical");