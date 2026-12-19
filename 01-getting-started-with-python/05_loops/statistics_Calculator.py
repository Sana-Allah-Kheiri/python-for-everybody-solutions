# In the third part of chapter five, we try to make use of loop to simulate statistical computations
# We are going to use python built-in stat functions + our own functions
# Measures of Spread: 1.Range, 2.Quartiles and Interquartile Range, 3.standard deviation, 4.variance & 5.Mean Absolute Deviation.
# Measures of central tendency: 1.Normal and weighted Mean or Average, 2.Median, 3.Mode.
# Measures of ranking: Q1, Q2, Q3.
from numpy import *
from statistics import *
import counting_items as cit

#Start of program
n = input('How many numeric data you have?');
n = int(n);
ListOfData = [];
for i in range(n):
    numData = float(input('Enter number: '));

    ListOfData.append(numData);


#COnverting list to array to use perform statistical operations
ArrayData = array(ListOfData);


print('\n Your Data: \n');
print ("\n " , ArrayData);

print('\n ===================== \n');
print('\n  Measures of Spread \n');
print('\n ===================== \n');

maxx = cit.findMax(ListOfData)
minn = cit.findMin(ListOfData)
rangg = maxx - minn
print('\n MAX : ' , maxx );
print('\n min : ' , minn );
print(f" Range = {rangg}");


q1 = percentile(ArrayData, 25)
q3 = percentile(ArrayData, 75)
iqr = q3 - q1

print('\n Interquartile Range : ' , iqr );
print('\n Quartile Deviation : ' , iqr / 2 );
print('\n Standard Deviation: ' , stdev(ArrayData));
print('\n Variance: ' , variance(ArrayData));
print('\n Absolute Mean Deviation:', abs(ArrayData-(mean(ArrayData))) );

print('\n ============================ \n');
print('\n Measures of central tendency \n');
print('\n ============================ \n');

if(len(ArrayData) > 0):
    avrg = sum(ArrayData) / len(ArrayData)
    print('Average = ',avrg);
else:
    print('There is no data!');

print('\n Q1 = ' , percentile(ArrayData, 25));
print('\n Median = Q2 =' , percentile(ArrayData, 50));
print('\n Q3 = ' , percentile(ArrayData, 75));
print('\n Mode = ', mode(ArrayData));