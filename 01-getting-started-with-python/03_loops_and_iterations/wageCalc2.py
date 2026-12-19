#Exercise 1 and 2 of Chapter 3 Part 3 
hours = input("How many hours did you work? ");

try:
    hours = float(hours);
except:
    hours = -1;
    
if(hours == -1):
    hours = input("Error! ReEnter work hour in numeric format: ");
    hours = float(hours);

rate = input("Enter payroll rate? US Dollar per hour");

try:
    rate = float(rate);
except:
    rate = -1;

if (rate == -1):
    rate = input("Error! ReEnter payroll rate in numeric format:");
    rate = float(rate);

if (hours>40):
    rate *= 1.5; 

print ("You will get " , rate * hours , " USD");
