# We use for i in collection to operate within collection such as File, Dictionary, etc
# i stands for iteration integer variable
for i in [5, 4, 3, 2, 1]:
    print(i);
print('First BlastOff.');

for i in range(5): # range(n) = 0 , 1, 2, ... , n-1
    print(i);
print('Second BlastOff.');

for i in range(1, 6): # range (i, j) = i , i+1, i+2, ... , j-1
    print(i);
print('Third BlastOff.');

# Collections can be also list of other data types such as strings
# In the following lines we say congrats to list of friends
friends = ['Bill Gates' , 'Elon Musk' , 'Steve Jobs' , 'Jack Dorsey'];
for friend in friends: # in keyword or reserved is similar to member operation in math of set theory
    print('\n Happy Xmas ' , friend);