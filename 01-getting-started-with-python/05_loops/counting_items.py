# Full archive at Day12 folder of https://github.com/Sana-Allah-Kheiri/100-Days-of-code

import sys
import time
retry = 1

def exitF(): # To exit the app
    print("Developed by...");
    print("Sana");
    time.sleep(1)
    print("ALLAH");
    time.sleep(1)
    print("Kheiri");
    sys.exit("Goodbye!")

def retryF(): # To improve user experience
    retry = input(" Type 0 to exit | Type 1 to restart ");
    retry = int(retry);
    if (retry == 0):
        exitF();
    else:
        retry = 1;

#Getting N items from user
def getData(n):
    ii = 0;
    ListOfData = [];
    for ii in range(n):
        numData = float(input('Enter number: '));
        ListOfData.append(numData);
    return ListOfData;


#define a function that counts item in a list
def countItem(listOfData, itemm):
    counterr = 0
    for it in listOfData:
        if (it == itemm):
            counterr+=1
    return(counterr)


def findMin(listOfData):
    minnn = None
    for iit in listOfData:
        if (minnn is None):
            minnn = iit
        elif(iit<minnn):
            minnn = iit
    return(minnn)


def findMax(listOfData):
    maxx = None
    for iit in listOfData:
        if (maxx is None):
            maxx = iit
        elif(iit > maxx):
            maxx = iit
    return(maxx)




# Start of script
while(retry == 1):
    print("""
 _                         ____                  _            
| |    ___   ___  _ __    / ___|___  _   _ _ __ | |_ ___ _ __ 
| |   / _ \ / _ \| '_ \  | |   / _ \| | | | '_ \| __/ _ \ '__|
| |__| (_) | (_) | |_) | | |__| (_) | |_| | | | | ||  __/ |   
|_____\___/ \___/| .__/   \____\___/ \__,_|_| |_|\__\___|_|   
                 |_|                                          

    """)

    n = int(input('How many numeric data you have?'));
    
    listOfData = getData(n); #saving data in list

    targetItem = int(input('Which item do you want to check its frequency'));

    freq = countItem(listOfData, targetItem)

    print(f"{targetItem} is repeated {freq} times in list")

    maxValue = findMax(listOfData)
    minValue = findMin(listOfData)

    print(f"MAX is {maxValue} , min is {minValue}")

   
    retryF();